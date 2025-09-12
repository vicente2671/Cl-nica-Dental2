from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Cita
from .models import Sucursal
from .serializers import SucursalSerializer
from .serializers import CitaSerializer
from .models import Box
from .serializers import BoxSerializer
from .models import Profesional
from .serializers import ProfesionalSerializer
from django.shortcuts import render
from rest_framework.decorators import action
from rest_framework.response import Response
from datetime import datetime, timedelta
from .models import Prestacion
from .serializers import PrestacionSerializer
from .models import Pago
from .serializers import PagoSerializer

class CitaViewSet(viewsets.ModelViewSet):
    queryset = Cita.objects.all().order_by("fecha_hora")
    serializer_class = CitaSerializer
    permission_classes = [AllowAny]  # 👈 acceso libre
    
    @action(detail=False, methods=["get"])
    def agenda_profesional(self, request):
        profesional_id = request.query_params.get("profesional")
        fecha_str = request.query_params.get("fecha")  # formato YYYY-MM-DD

        if not profesional_id or not fecha_str:
            return Response({"error": "Se requiere 'profesional' y 'fecha' (YYYY-MM-DD)"}, status=400)

        try:
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
        except ValueError:
            return Response({"error": "Formato de fecha inválido, use YYYY-MM-DD"}, status=400)

        inicio = datetime.combine(fecha, datetime.min.time())
        fin = datetime.combine(fecha, datetime.max.time())

        citas = Cita.objects.filter(
            profesional_id=profesional_id,
            fecha_hora__range=(inicio, fin)
        ).order_by("fecha_hora")

        serializer = self.get_serializer(citas, many=True)
        return Response(serializer.data)


# Create your views here.
class SucursalViewSet(viewsets.ModelViewSet):
    queryset = Sucursal.objects.all().order_by("nombre")
    serializer_class = SucursalSerializer
    permission_classes = [AllowAny]  # todo público para pruebas
    
class BoxViewSet(viewsets.ModelViewSet):
    queryset = Box.objects.all().order_by("numero")
    serializer_class = BoxSerializer
    permission_classes = [AllowAny]  # público para pruebas
    
    
class ProfesionalViewSet(viewsets.ModelViewSet):
    queryset = Profesional.objects.all().order_by("nombre")
    serializer_class = ProfesionalSerializer
    permission_classes = [AllowAny]  # público para pruebas
    
    
class PrestacionViewSet(viewsets.ModelViewSet):
    queryset = Prestacion.objects.all().order_by("nombre")
    serializer_class = PrestacionSerializer
    permission_classes = [AllowAny]  # público para pruebas
    
    
class PagoViewSet(viewsets.ModelViewSet):
    queryset = Pago.objects.all().order_by("-fecha_pago")
    serializer_class = PagoSerializer
    permission_classes = [AllowAny]