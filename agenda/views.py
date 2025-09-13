# agenda/views.py
from datetime import date
from django.shortcuts import render
from pacientes.models import Paciente
from citas.models import Cita
from pagos.models import Pago
from agenda.models import Profesional,Sucursal, Box  # si no usas el conteo, puedes quitarlo
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    hoy = date.today()
    context = {
        "total_pacientes": Paciente.objects.count(),
        "total_citas": Cita.objects.count(),
        "total_pagos": Pago.objects.count(),
        "total_profesionales": Profesional.objects.count(),
        # lista de citas de hoy ordenadas por hora_inicio
        "citas_hoy": (
            Cita.objects
            .select_related("paciente", "profesional", "box")
            .filter(fecha=hoy)
            .order_by("hora_inicio")
        ),
    }
    return render(request, "agenda/dashboard.html", context)

@login_required
def agenda_view(request):
    hoy = date.today()
    suc_id = request.GET.get("sucursal")
    sucursal = None

    qs_boxes = Box.objects.filter(activo=True).select_related("sucursal")
    if suc_id:
        qs_boxes = qs_boxes.filter(sucursal_id=suc_id)
        sucursal = Sucursal.objects.filter(pk=suc_id).first()

    boxes = qs_boxes.order_by("sucursal__codigo", "nombre")[:8]  # muestra hasta 8 columnas (ajustable)
    agenda = []
    for b in boxes:
        citas = (
            Cita.objects
            .select_related("paciente","profesional","box","sucursal")
            .filter(fecha=hoy, box=b)
            .order_by("hora_inicio")
        )
        agenda.append((b, citas))

    ctx = {
        "sucursales": Sucursal.objects.filter(activa=True).order_by("nombre"),
        "sucursal": sucursal,
        "agenda": agenda,
        "hoy": hoy,
    }
    return render(request, "agenda/agenda.html", ctx)
