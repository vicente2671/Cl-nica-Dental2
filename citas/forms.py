from django import forms
from .models import Cita
from agenda.models import Box

class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = ["fecha","hora_inicio","hora_fin","sucursal","box","profesional","paciente","estado","notas"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        suc = None
        # Si viene por GET/POST
        if self.data.get("sucursal"):
            try:
                suc = int(self.data.get("sucursal"))
            except (TypeError, ValueError):
                pass
        # Si estamos editando, toma la sucursal de la instancia
        elif self.instance.pk:
            suc = self.instance.sucursal_id

        if suc:
            self.fields["box"].queryset = Box.objects.filter(sucursal_id=suc, activo=True).order_by("nombre")
        else:
            self.fields["box"].queryset = Box.objects.none()

    def clean(self):
        cleaned = super().clean()
        suc = cleaned.get("sucursal")
        box = cleaned.get("box")
        if suc and box and box.sucursal_id != suc.id:
            self.add_error("box", "El box seleccionado no pertenece a la sucursal.")
        return cleaned
