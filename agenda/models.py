# agenda/models.py
from django.db import models

class Sucursal(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20, unique=True)
    direccion = models.CharField(max_length=255, blank=True)
    activa = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

class Box(models.Model):
    nombre = models.CharField(max_length=50)
    sucursal = models.ForeignKey(Sucursal, on_delete=models.PROTECT, related_name="boxes")
    activo = models.BooleanField(default=True)

    class Meta:
        unique_together = ("sucursal", "nombre")  # no repetir nombre de box dentro de la misma sede

    def __str__(self):
        return f"{self.sucursal.codigo} / {self.nombre}"

class Profesional(models.Model):
    nombre = models.CharField(max_length=120)
    especialidad = models.CharField(max_length=120, blank=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
