from django.urls import path
from . import views

app_name = 'pacientes'

urlpatterns = [
    path('', views.pacientes_lista, name='lista'),
    path('nuevo/', views.paciente_crear, name='crear'),
    path('<int:pk>/editar/', views.paciente_editar, name='editar'),
    path('<int:pk>/eliminar/', views.paciente_eliminar, name='eliminar'),
]
