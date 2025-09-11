from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Paciente
from .serializers import PacienteSerializer
from rest_framework.permissions import AllowAny


class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all().order_by('apellido')
    serializer_class = PacienteSerializer
    permission_classes = [AllowAny]   # 👈 acceso libre, no pide token 👈 acceso libre, no pide token
