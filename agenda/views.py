from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Paciente

# ==========================
# HOME
# ==========================
def home(request):
    return render(request, "agenda/index.html")

# ==========================
# IDENTIFICACIÓN DEL PACIENTE
# ==========================
def identificar_paciente(request):
    if request.method == "POST":
        rut = request.POST.get("rut")

        try:
            paciente = Paciente.objects.get(rut=rut)
            # Si existe → pasa directo al paso combinado (especialidad + horas)
            return redirect("agendar_hora", paciente_id=paciente.id)
        except Paciente.DoesNotExist:
            messages.warning(request, "Paciente no encontrado. Regístrese primero.")
            return redirect("registrar_paciente")

    return render(request, "agenda/identificar.html")

# ==========================
# REGISTRO DE PACIENTE
# ==========================
def registrar_paciente(request):
    if request.method == "POST":
        rut = request.POST.get("rut")
        nombre = request.POST.get("nombre")
        apellido = request.POST.get("apellido")
        prevision = request.POST.get("prevision")
        telefono = request.POST.get("telefono")
        email = request.POST.get("email")

        if Paciente.objects.filter(rut=rut).exists():
            messages.error(request, "Este RUT ya está registrado.")
        elif Paciente.objects.filter(email=email).exists():
            messages.error(request, "Este email ya está registrado.")
        else:
            paciente = Paciente.objects.create(
                rut=rut,
                nombre=nombre,
                apellido=apellido,
                prevision=prevision,
                telefono=telefono,
                email=email,
            )
            messages.success(request, "Paciente registrado con éxito.")
            return redirect("agendar_hora", paciente_id=paciente.id)

    return render(request, "agenda/registrar.html")

# ==========================
# AGENDA: Especialidad + Citas disponibles
# ==========================
def agendar_hora(request, paciente_id):
    especialidades = [
        "Odontología General",
        "Ortodoncia",
        "Endodoncia",
        "Odontopediatría",
        "Implantes",
        "Extracción",
        "Limpieza Dental",
    ]

    especialidad_seleccionada = None
    citas_disponibles = []

    if request.method == "POST":
        especialidad_seleccionada = request.POST.get("especialidad")

        # 🔹 Datos de prueba (luego desde la BD)
        citas_disponibles = [
            {"sucursal": "Quilicura", "profesional": "Karen Lopez Stekl", "hora": "15-09-2025 08:00"},
            {"sucursal": "Quilicura", "profesional": "Luis Estrada Tortolero", "hora": "15-09-2025 08:15"},
            {"sucursal": "Quilicura", "profesional": "Carolina Diaz Saez", "hora": "15-09-2025 09:15"},
            {"sucursal": "Quilicura", "profesional": "Mario Vergara Rojas", "hora": "15-09-2025 10:30"},
            {"sucursal": "Quilicura", "profesional": "Shirley Valverde Arevalo", "hora": "15-09-2025 10:30"},
        ]

    return render(request, "agenda/agendar.html", {
        "paciente_id": paciente_id,
        "especialidades": especialidades,
        "especialidad_seleccionada": especialidad_seleccionada,
        "citas": citas_disponibles,
    })

def confirmar_cita(request, paciente_id, sucursal, profesional, hora, especialidad):
    return render(request, "agenda/confirmar.html", {
        "paciente_id": paciente_id,
        "sucursal": sucursal,
        "profesional": profesional,
        "hora": hora,
        "especialidad": especialidad,
    })

def agendar_hora(request, paciente_id):
    # Lista de especialidades
    especialidades = [
        "Odontología General",
        "Ortodoncia",
        "Endodoncia",
        "Odontopediatría",
        "Implantes",
        "Extracción",
        "Limpieza Dental",
    ]

    # Lista de sucursales (7 clínicas)
    SUCURSALES = [
        "Quilicura",
        "Puente Alto",
        "Alameda",
        "Ñuñoa",
        "Providencia",
        "Maipú",
        "La Florida",
    ]

    especialidad_seleccionada = None
    citas_disponibles = []

    if request.method == "POST":
        especialidad_seleccionada = request.POST.get("especialidad")

        # 🔹 Citas de prueba con distintas sucursales
        citas_disponibles = [
            {"sucursal": "Quilicura", "profesional": "Karen Lopez Stekl", "hora": "15-09-2025 08:00"},
            {"sucursal": "Puente Alto", "profesional": "Luis Estrada Tortolero", "hora": "15-09-2025 08:15"},
            {"sucursal": "Alameda", "profesional": "Carolina Diaz Saez", "hora": "15-09-2025 09:15"},
            {"sucursal": "Ñuñoa", "profesional": "Mario Vergara Rojas", "hora": "15-09-2025 10:30"},
            {"sucursal": "Providencia", "profesional": "Shirley Valverde Arevalo", "hora": "15-09-2025 11:00"},
            {"sucursal": "Maipú", "profesional": "Diego Castro Morales", "hora": "15-09-2025 11:30"},
            {"sucursal": "La Florida", "profesional": "Andrea Gómez Riquelme", "hora": "15-09-2025 12:00"},
        ]

    # Renderizamos el template y le pasamos la info
    return render(request, "agenda/agendar.html", {
        "paciente_id": paciente_id,
        "especialidades": especialidades,
        "especialidad_seleccionada": especialidad_seleccionada,
        "citas": citas_disponibles,
        "sucursales": SUCURSALES,
    })

from .models import Cita, Paciente

def pagar_cita(request, paciente_id, sucursal, profesional, hora, especialidad):
    if request.method == "POST":
        metodo_pago = request.POST.get("metodo_pago")

        paciente = Paciente.objects.get(id=paciente_id)
        cita = Cita.objects.create(
            paciente=paciente,
            sucursal=sucursal,
            profesional=profesional,
            especialidad=especialidad,
            fecha_hora=hora,
            pagada=True
        )
        messages.success(request, f"Pago realizado con {metodo_pago}. Cita registrada con éxito.")
        return redirect("consultar_citas")

    return render(request, "agenda/pagar.html", {
        "paciente_id": paciente_id,
        "sucursal": sucursal,
        "profesional": profesional,
        "hora": hora,
        "especialidad": especialidad,
    })

from .models import Cita, Paciente




# ==========================
# CONSULTAR / ANULAR CITAS
# ==========================
def consultar_citas(request):
    rut = request.GET.get("rut")  # el usuario escribe su RUT para consultar
    citas = []

    if rut:
        try:
            paciente = Paciente.objects.get(rut=rut)
            citas = Cita.objects.filter(paciente=paciente)
        except Paciente.DoesNotExist:
            citas = []

    return render(request, "agenda/consultar.html", {
        "citas": citas,
        "rut": rut,
    })
    
def anular_cita(request, cita_id):
    try:
        cita = Cita.objects.get(id=cita_id)
        cita.delete()
        messages.success(request, "La cita fue anulada con éxito.")
    except Cita.DoesNotExist:
        messages.error(request, "La cita no existe.")
    return redirect("consultar_citas")


# ==========================
# CONTACTO
# ==========================
def contacto(request):
    return render(request, "agenda/contacto.html")
