from rest_framework import serializers
from .models import UsuarioPersonalizado
from .models import Paciente
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsuarioPersonalizado
        fields = ["id", "username", "email", "rol"]

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = "__all__"