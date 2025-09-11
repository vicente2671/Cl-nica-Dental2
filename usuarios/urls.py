from django.urls import path
from .views import UsuarioListView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views
urlpatterns = [
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("usuarios/", UsuarioListView.as_view(), name="usuarios"),
    path("pacientes/buscar/<str:rut>/", views.buscar_paciente_por_rut, name="buscar_paciente_por_rut"),
]
