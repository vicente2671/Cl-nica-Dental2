from django.contrib.auth.models import AbstractUser
from django.db import models

class UsuarioPersonalizado(AbstractUser):
    ROLES = (
        ("admin", "Administrador"),
        ("recepcion", "Recepcionista"),
        ("profesional", "Profesional"),
    )
    rol = models.CharField(max_length=20, choices=ROLES, default="recepcion")

    def __str__(self):
        return f"{self.username} ({self.get_rol_display()})"
from django.db import models

# Create your models here.

class Paciente(models.Model):
    rut = models.CharField(max_length=12, unique=True)  # Ej: 12345678-9
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.rut} - {self.nombre} {self.apellido}"
