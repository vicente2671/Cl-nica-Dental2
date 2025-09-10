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
