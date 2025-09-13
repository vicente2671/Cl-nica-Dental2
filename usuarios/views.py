from django.contrib.auth import authenticate, login, logout, get_user_model
from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import RegistroForm, LoginForm
from pacientes.models import Paciente

User = get_user_model()

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                next_url = request.GET.get("next") or reverse("dashboard")
                return redirect(next_url)
            form.add_error(None, "Credenciales inválidas.")
    else:
        form = LoginForm()
    return render(request, "usuarios/login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("usuarios:login")

def registro_paciente(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            cd = form.cleaned_data
            pac, created = Paciente.objects.get_or_create(
                rut=cd["rut"],
                defaults={
                    "nombre": cd.get("nombre"),
                    "apellido": cd.get("apellido"),
                    "telefono": cd.get("telefono", ""),
                    "direccion": cd.get("direccion", ""),
                    "email": cd.get("email") or "",
                    "fecha_nacimiento": cd.get("fecha_nacimiento"),
                },
            )
            # si tu modelo Paciente tiene campo user (OneToOne), vincúlalo si está
            if hasattr(pac, "user") and pac.user is None:
                pac.user = user
                pac.save()

            login(request, user)
            return redirect("dashboard")
    else:
        form = RegistroForm()
    return render(request, "usuarios/registro.html", {"form": form})
