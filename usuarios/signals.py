from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from pacientes.models import Paciente
from citas.models import Cita
from pagos.models import Pago

@receiver(post_migrate)
def create_groups_and_perms(sender, **kwargs):
    # Grupos base
    admin_group, _ = Group.objects.get_or_create(name="Administrador")
    recep_group, _ = Group.objects.get_or_create(name="Recepcionista")
    odonto_group, _ = Group.objects.get_or_create(name="Odontólogo")

    # Permisos por modelo (ajústalo si quieres más fino)
    def perms_for(model, codename_prefixes=("view", "add", "change")):
        ct = ContentType.objects.get_for_model(model)
        return Permission.objects.filter(content_type=ct, codename__regex=f"^({'|'.join(codename_prefixes)})_")

    # Asignación básica:
    # - Admin: todo (normalmente usaremos usuarios is_superuser, pero por si acaso)
    for p in Permission.objects.all():
        admin_group.permissions.add(p)

    # - Recepcionista: ver/crear/editar Paciente, Cita, Pago
    for model in (Paciente, Cita, Pago):
        for p in perms_for(model, ("view", "add", "change")):
            recep_group.permissions.add(p)

    # - Odontólogo: ver pacientes/citas/pagos, cambiar cita (ej. confirmar/atender)
    for model in (Paciente, Cita, Pago):
        for p in perms_for(model, ("view",)):
            odonto_group.permissions.add(p)
    for p in perms_for(Cita, ("change",)):
        odonto_group.permissions.add(p)
