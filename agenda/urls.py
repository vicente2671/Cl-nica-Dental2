from django.urls import path
from . import views

app_name = 'agenda'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path("agenda/", views.agenda_view, name="agenda"),  # Agenda detallada
]
