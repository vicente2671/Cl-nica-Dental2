from django.shortcuts import render, get_object_or_404, redirect
from .models import Cita
from django.contrib.auth.decorators import login_required
from .forms import CitaForm

# Lista de citas
@login_required
def citas_lista(request):
    citas = Cita.objects.all()
    return render(request, 'citas/lista.html', {'citas': citas})

# Crear cita
@login_required
def cita_crear(request):
    if request.method == 'POST':
        form = CitaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('citas:lista')
    else:
        form = CitaForm()
    return render(request, 'citas/formulario.html', {'form': form, 'modo': 'Crear'})

# Editar cita
@login_required
def cita_editar(request, pk):
    cita = get_object_or_404(Cita, pk=pk)
    if request.method == 'POST':
        form = CitaForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            return redirect('citas:lista')
    else:
        form = CitaForm(instance=cita)
    return render(request, 'citas/formulario.html', {'form': form, 'modo': 'Editar'})

# Eliminar cita
@login_required
def cita_eliminar(request, pk):
    cita = get_object_or_404(Cita, pk=pk)
    if request.method == 'POST':
        cita.delete()
        return redirect('citas:lista')
    return render(request, 'citas/confirmar_eliminar.html', {'cita': cita})
