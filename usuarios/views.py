from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework import generics
from .models import UsuarioPersonalizado
from .serializers import UsuarioSerializer

class UsuarioListView(generics.ListAPIView):
    queryset = UsuarioPersonalizado.objects.all()
    serializer_class = UsuarioSerializer
