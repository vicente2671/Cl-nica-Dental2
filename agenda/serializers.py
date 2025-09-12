from rest_framework import serializers, viewsets
from .models import Sucursal
from .models import Box
from .models import Profesional
from .models import Cita, Prestacion


class CitaSerializer(serializers.ModelSerializer):
    # opcional: mostrar también el total calculado
    total_prestaciones = serializers.SerializerMethodField()

    class Meta:
        model = Cita
        fields = "__all__"

    def get_total_prestaciones(self, obj):
        return obj.total_prestaciones()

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
        
from .models import Prestacion

class PrestacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prestacion
        fields = "__all__"
        
from .models import Pago

class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = "__all__"
