from django.contrib.auth.hashers import is_password_usable, make_password
from django.db import migrations


def normalizar_contrasenas(apps, schema_editor):
    Usuario = apps.get_model('diario_personal', 'Usuario')
    for usuario in Usuario.objects.all().iterator():
        cambios = []

        if usuario.password and not is_password_usable(usuario.password):
            usuario.password = make_password(usuario.password)
            cambios.append('password')

        if usuario.password and usuario.contrasena != usuario.password:
            usuario.contrasena = usuario.password
            cambios.append('contrasena')

        if cambios:
            usuario.save(update_fields=cambios)


class Migration(migrations.Migration):
    dependencies = [
        ('diario_personal', '0004_alter_usuario_options_alter_usuario_managers_and_more'),
    ]

    operations = [
        migrations.RunPython(normalizar_contrasenas, migrations.RunPython.noop),
    ]
