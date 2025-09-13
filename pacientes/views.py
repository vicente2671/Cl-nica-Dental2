from django.shortcuts import render, get_object_or_404, redirect
from .models import Paciente
from .forms import PacienteForm
from django.contrib.auth.decorators import login_required


# Listar pacientes
@login_required
def pacientes_lista(request):
    pacientes = Paciente.objects.all()
    return render(request, 'pacientes/lista.html', {'pacientes': pacientes})

# Crear paciente
@login_required
def paciente_crear(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pacientes:lista')
    else:
        form = PacienteForm()
    return render(request, 'form_template.html', {
        'form': form,
        'titulo': 'Registrar Paciente',
        'icono': 'fas fa-user-plus',
        'volver_url': '/pacientes/'
    })


# Editar paciente
@login_required
def paciente_editar(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            return redirect('pacientes:lista')
    else:
        form = PacienteForm(instance=paciente)
    return render(request, 'pacientes/formulario.html', {'form': form, 'modo': 'Editar'})

# Eliminar paciente
@login_required
def paciente_eliminar(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        paciente.delete()
        return redirect('pacientes:lista')
    return render(request, 'pacientes/confirmar_eliminar.html', {'paciente': paciente})
