from django.contrib.auth.models import Group, Permission

NOMBRE_GRUPO_BASICO = 'Usuarios del diario'

# (modelo, acciones) que necesita una persona normal para usar el diario.
PERMISOS_BASICOS = {
    'entradadiario': ('view', 'add', 'change', 'delete'),
    'historialentrada': ('view', 'add', 'change', 'delete'),
    'categoria': ('view', 'add'),
    'etiqueta': ('view', 'add'),
    'usuario': ('view', 'change', 'delete'),   # solo su propia cuenta (lo limita la vista)
}


def obtener_grupo_basico():
    """Crea (si no existe) el grupo con los permisos basicos y lo devuelve."""
    grupo, _ = Group.objects.get_or_create(name=NOMBRE_GRUPO_BASICO)
    codenames = [f'{accion}_{modelo}'
                 for modelo, acciones in PERMISOS_BASICOS.items()
                 for accion in acciones]
    permisos = Permission.objects.filter(
        content_type__app_label='diario_personal',
        codename__in=codenames,
    )
    grupo.permissions.set(permisos)
    return grupo


def asignar_grupo_basico(usuario):
    """Deja al usuario dentro del grupo basico para que pueda usar la app."""
    usuario.groups.add(obtener_grupo_basico())
