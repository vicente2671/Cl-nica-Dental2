from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework import generics
from .models import UsuarioPersonalizado
from .serializers import UsuarioSerializer
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import Paciente
from .serializers import PacienteSerializer


class UsuarioListView(generics.ListAPIView):
    queryset = UsuarioPersonalizado.objects.all()
    serializer_class = UsuarioSerializer
    
@api_view(["GET"])
@permission_classes([AllowAny])  # 🔓 Público, sin token
def buscar_paciente_por_rut(request, rut):
    try:
        paciente = Paciente.objects.get(rut=rut)
        serializer = PacienteSerializer(paciente)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except Paciente.DoesNotExist:
        return Response(
            {"detail": "Paciente no encontrado"},
            status=status.HTTP_404_NOT_FOUND
        )

