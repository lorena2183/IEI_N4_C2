from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario
from .models import Categoria
from .models import Etiqueta
from .models import EntradaDiario
from .models import HistorialEntrada


class UsuarioAdmin(UserAdmin):
    ordering = ('nombre_usuario',)
    list_display = ('nombre_usuario', 'email', 'is_staff', 'is_active')
    search_fields = ('nombre_usuario', 'email')
    fieldsets = (
        (None, {'fields': ('nombre_usuario', 'password')}),
        ('Información personal', {'fields': ('email', 'fecha_nacimiento')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Fechas', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('nombre_usuario', 'email', 'fecha_nacimiento', 'password1', 'password2'),
        }),
    )


admin.site.register(Usuario, UsuarioAdmin)
admin.site.register(Categoria)
admin.site.register(Etiqueta)
admin.site.register(EntradaDiario)
admin.site.register(HistorialEntrada) 
