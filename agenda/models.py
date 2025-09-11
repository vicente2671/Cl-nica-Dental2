from django.db import models
from pacientes.models import Paciente

class Sucursal(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.nombre

class Box(models.Model):
    numero = models.CharField(max_length=10)   # Ej: "Box 1"
    sucursal = models.ForeignKey(Sucursal, on_delete=models.CASCADE, related_name="boxes")

    def __str__(self):
        return f"{self.numero} - {self.sucursal.nombre}"


class Profesional(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nombre} ({self.especialidad})"


from pacientes.models import Paciente

class Cita(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name="citas")
    profesional = models.ForeignKey(Profesional, on_delete=models.CASCADE, related_name="citas")
    box = models.ForeignKey(Box, on_delete=models.CASCADE, related_name="citas")
    fecha_hora = models.DateTimeField()
    estado = models.CharField(
        max_length=20,
        choices=[
            ("Programada", "Programada"),
            ("Confirmada", "Confirmada"),
            ("Cancelada", "Cancelada")
        ],
        default="Programada"
    )

    def __str__(self):
        return f"Cita de {self.paciente.nombre} con {self.profesional.nombre} en {self.box} el {self.fecha_hora}"


