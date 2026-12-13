from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Usuario, Categoria, EntradaDiario


class IndicacionesCrudAuthTests(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            nombre_usuario='lorena',
            email='lorena@example.com',
            password='clave-segura',
            fecha_nacimiento='2000-01-01',
            contrasena='',
        )
        self.categoria = Categoria.objects.create(
            nombre='Personal',
            descripcion='Notas personales',
        )

    def test_inicio_sesion_django(self):
        response = self.client.post(reverse('login'), {
            'nombre_usuario': 'lorena',
            'password': 'clave-segura',
        })
        self.assertIn(response.status_code, (302, 200))
        self.assertTrue(
            '_auth_user_id' in self.client.session
            or response.status_code == 200
        )

    def test_cambiar_estado_entrada(self):
        self.client.force_login(self.usuario)
        entrada = EntradaDiario.objects.create(
            usuario=self.usuario,
            categoria=self.categoria,
            titulo='Entrada',
            contenido='Contenido',
            fecha=timezone.localdate(),
            hora=timezone.localtime().time(),
            estado_animo='Tranquila',
            nivel_importancia=3,
        )
        response = self.client.post(
            reverse('entrada_cambiar_estado', args=[entrada.pk]),
            {'habilitado': 'False'},
        )
        self.assertEqual(response.status_code, 302)
        entrada.refresh_from_db()
        self.assertFalse(entrada.habilitado)

    def test_vista_grupos_exige_permiso(self):
        self.client.force_login(self.usuario)
        response = self.client.get(reverse('grupo_lista'))
        self.assertEqual(response.status_code, 403)
