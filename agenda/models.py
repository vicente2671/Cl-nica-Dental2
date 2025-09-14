from django.db import models

class Paciente(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    prevision = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Cita(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    sucursal = models.CharField(max_length=100)
    profesional = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    fecha_hora = models.CharField(max_length=50)  # más adelante podemos cambiarlo a DateTimeField
    pagada = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.paciente} - {self.especialidad} - {self.fecha_hora}"
