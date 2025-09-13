# citas/models.py
from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from pacientes.models import Paciente
from agenda.models import Sucursal, Box, Profesional

ESTADOS = (
    ("Programada", "Programada"),
    ("Confirmada", "Confirmada"),
    ("Completada", "Completada"),
    ("Cancelada", "Cancelada"),
    ("Inasistencia", "Inasistencia"),
)

class Cita(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.PROTECT)
    sucursal = models.ForeignKey(Sucursal, on_delete=models.PROTECT, null=True, blank=True)
    box       = models.ForeignKey(Box,       on_delete=models.PROTECT, null=True, blank=True)
    profesional = models.ForeignKey(Profesional, on_delete=models.PROTECT, null=True, blank=True)
    fecha = models.DateField()
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField(null=True, blank=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="Programada")
    notas = models.TextField(blank=True)

    # Recordatorios
    recordatorio_horas = models.PositiveIntegerField(default=24)  # 24h antes
    recordatorio_enviado = models.BooleanField(default=False)

    class Meta:
        ordering = ["fecha", "hora_inicio"]

    def __str__(self):
        return f"{self.fecha} {self.hora_inicio} - {self.paciente} ({self.professional_display})"

    @property
    def professional_display(self):
        return f"{self.profesional}"

    def clean(self):
        # Validar que no se solape con otra cita del mismo box o mismo profesional
        qs = Cita.objects.exclude(pk=self.pk).filter(fecha=self.fecha)

        # ventana de tiempo
        hi = self.hora_inicio
        hf = self.hora_fin or self.hora_inicio

        # solape por box
        box_overlap = qs.filter(
            box=self.box,
            hora_inicio__lt=hf,
            hora_fin__gt=hi if self.hora_fin else self.hora_inicio
        ).exists()

        # solape por profesional
        prof_overlap = qs.filter(
            profesional=self.profesional,
            hora_inicio__lt=hf,
            hora_fin__gt=hi if self.hora_fin else self.hora_inicio
        ).exists()

        if box_overlap:
            raise ValidationError("Ya existe una cita en ese Box en el horario seleccionado.")
        if prof_overlap:
            raise ValidationError("El profesional ya tiene una cita en ese horario.")

    def datetime_inicio(self):
        return timezone.make_aware(timezone.datetime.combine(self.fecha, self.hora_inicio))
    
    
class Prestacion(models.Model):
    codigo = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=120)
    arancel_base = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

class Atencion(models.Model):
    cita = models.OneToOneField(Cita, on_delete=models.CASCADE, related_name="atencion")
    notas_clinicas = models.TextField(blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def total(self):
        return sum(det.subtotal for det in self.detalles.all())

class AtencionPrestacion(models.Model):
    atencion = models.ForeignKey(Atencion, on_delete=models.CASCADE, related_name="detalles")
    prestacion = models.ForeignKey(Prestacion, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        if not self.precio_unitario:
            self.precio_unitario = self.prestacion.arancel_base
        self.subtotal = (self.precio_unitario or 0) * (self.cantidad or 0)
        super().save(*args, **kwargs)

