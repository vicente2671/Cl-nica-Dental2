from django.shortcuts import render, get_object_or_404, redirect
from .models import Pago
from .forms import PagoForm
from django.contrib.auth.decorators import login_required


def pagos_lista(request):
    pagos = Pago.objects.all()
    return render(request, 'pagos/lista.html', {'pagos': pagos})

# ejemplo crear
@login_required
def pago_crear(request):
    if request.method == "POST":
        form = PagoForm(request.POST)
        if form.is_valid():
            form.save()
            # redirige a lista
    else:
        form = PagoForm()
    return render(request, "pagos/form.html", {"form": form})

@login_required
def pago_editar(request, pk):
    pago = get_object_or_404(Pago, pk=pk)
    if request.method == 'POST':
        form = PagoForm(request.POST, instance=pago)
        if form.is_valid():
            form.save()
            return redirect('pagos:lista')
    else:
        form = PagoForm(instance=pago)
    return render(request, 'pagos/formulario.html', {'form': form, 'modo': 'Editar'})

@login_required
def pago_eliminar(request, pk):
    pago = get_object_or_404(Pago, pk=pk)
    if request.method == 'POST':
        pago.delete()
        return redirect('pagos:lista')
    return render(request, 'pagos/confirmar_eliminar.html', {'pago': pago})
from django.shortcuts import render

# Create your views here.
