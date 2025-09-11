from rest_framework import serializers, viewsets
from .models import Cita
from .models import Sucursal
from .models import Box
from .models import Profesional

class CitaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cita
        fields = "__all__"

class CitaViewSet(viewsets.ModelViewSet):
    queryset = Cita.objects.all().order_by("fecha_hora")
    serializer_class = CitaSerializer

class SucursalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sucursal
        fields = "__all__"


class BoxSerializer(serializers.ModelSerializer):
    class Meta:
        model = Box
        fields = "__all__"
        
class ProfesionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profesional
        fields = "__all__"