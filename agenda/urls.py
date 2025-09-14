from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('reserva/', views.identificar_paciente, name='identificar_paciente'),
    path('registrar/', views.registrar_paciente, name='registrar_paciente'),

    # ✅ Nueva ruta para la vista combinada
    path('agendar/<int:paciente_id>/', views.agendar_hora, name='agendar_hora'),

    path('mis-citas/', views.consultar_citas, name='consultar_citas'),
    path('contacto/', views.contacto, name='contacto'),
    path('confirmar/<int:paciente_id>/<str:sucursal>/<str:profesional>/<str:hora>/<str:especialidad>/',views.confirmar_cita,name='confirmar_cita'),
    path('pagar/<int:paciente_id>/<str:sucursal>/<str:profesional>/<str:hora>/<str:especialidad>/',views.pagar_cita,name='pagar_cita'),
    path('anular/<int:cita_id>/', views.anular_cita, name='anular_cita'),


]
