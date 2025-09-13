from django.urls import path
from . import views

app_name = 'pagos'

urlpatterns = [
    path('', views.pagos_lista, name='lista'),
    path('nuevo/', views.pago_crear, name='crear'),
    path('<int:pk>/editar/', views.pago_editar, name='editar'),
    path('<int:pk>/eliminar/', views.pago_eliminar, name='eliminar'),
]
