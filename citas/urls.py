from django.urls import path
from . import views

app_name = 'citas'

urlpatterns = [
    path('', views.citas_lista, name='lista'),
    path('nueva/', views.cita_crear, name='crear'),
    path('<int:pk>/editar/', views.cita_editar, name='editar'),
    path('<int:pk>/eliminar/', views.cita_eliminar, name='eliminar'),
]
