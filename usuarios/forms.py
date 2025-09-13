from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()

class LoginForm(forms.Form):
    username = forms.CharField(label="Usuario o email")
    password = forms.CharField(widget=forms.PasswordInput, label="Contraseña")

class RegistroForm(UserCreationForm):
    # Datos de la ficha del paciente (básicos)
    nombre = forms.CharField(max_length=100)
    apellido = forms.CharField(max_length=100)
    rut = forms.CharField(max_length=12, label="RUT")
    telefono = forms.CharField(max_length=20, required=False)
    direccion = forms.CharField(max_length=200, required=False)
    fecha_nacimiento = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")  # password1 y password2 vienen en UserCreationForm
