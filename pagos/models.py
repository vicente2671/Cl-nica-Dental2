from django.db import models
from citas.models import Cita
from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete

MEDIOS = (
    ("efectivo", "Efectivo"),
    ("tarjeta", "Tarjeta"),
    ("transferencia", "Transferencia"),
)

ESTADO_PAGO = (
    ("pendiente", "Pendiente"),
    ("pagado", "Pagado"),
    ("anulado", "Anulado"),
)

class Pago(models.Model):
    cita = models.ForeignKey(Cita, on_delete=models.CASCADE, related_name="pagos")
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    medio = models.CharField(max_length=20, choices=MEDIOS)              # <— campo correcto
    estado = models.CharField(max_length=20, choices=ESTADO_PAGO, default="pagado")
    fecha_pago = models.DateTimeField(auto_now_add=True)

    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-fecha_pago"]

    def __str__(self):
        return f"Pago {self.monto} ({self.medio}) - Cita #{self.cita_id}"
    
@receiver(post_save, sender=Pago)
def marcar_cita_completada_si_pagada(sender, instance, created, **kwargs):
    """
    Si el pago está en estado 'pagado', marca la cita como 'completada'.
    """
    try:
        if instance.estado == "pagado":
            cita = instance.cita
            # Solo actualiza si aún no está completada
            if getattr(cita, "estado", None) != "completada":
                cita.estado = "completada"
                cita.save(update_fields=["estado"])
    except Exception:
        # Evita romper el flujo si algo sale mal; puedes loguearlo si quieres
        pass
    
@receiver(post_save, sender=Pago)
def marcar_cita_completada_si_pagada(sender, instance, created, **kwargs):
    # Si el pago quedó 'pagado', marcamos la cita como 'completada'
    if getattr(instance, "estado", None) == "pagado":
        cita = instance.cita
        if getattr(cita, "estado", None) != "completada":
            cita.estado = "completada"
            cita.save(update_fields=["estado"])


# (Opcional) revertir si se anula o se elimina el pago
@receiver(post_save, sender=Pago)
def revertir_si_anulado(sender, instance, created, **kwargs):
    if getattr(instance, "estado", None) == "anulado":
        cita = instance.cita
        if not cita.pagos.filter(estado="pagado").exists():
            if getattr(cita, "estado", None) != "programada":
                cita.estado = "programada"
                cita.save(update_fields=["estado"])

@receiver(post_delete, sender=Pago)
def revertir_si_eliminado(sender, instance, **kwargs):
    cita = instance.cita
    if not cita.pagos.filter(estado="pagado").exists():
        if getattr(cita, "estado", None) != "programada":
            cita.estado = "programada"
            cita.save(update_fields=["estado"])

