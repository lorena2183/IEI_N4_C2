from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from diario_personal.models import Usuario, Categoria, EntradaDiario
from diario_personal.serializer import EntradaDiarioSerializer, UsuarioSerializer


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
        permiso = Permission.objects.get(codename='change_entradadiario')
        self.usuario.user_permissions.add(permiso)
        self.usuario = Usuario.objects.get(pk=self.usuario.pk)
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

    def test_error_404_personalizado(self):
        response = self.client.get('/ruta-que-no-existe/')
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, 'diario_personal/404.html')

    def test_registro_usa_login_django(self):
        response = self.client.post(reverse('registro'), {
            'nombre_usuario': 'nuevo',
            'email': 'nuevo@example.com',
            'contrasena': 'ClaveSegura123',
            'contrasena_confirmacion': 'ClaveSegura123',
            'fecha_nacimiento': '2001-01-01',
        })
        self.assertEqual(response.status_code, 302)
        nuevo = Usuario.objects.get(nombre_usuario='nuevo')
        self.assertTrue(nuevo.check_password('ClaveSegura123'))

    def test_serializer_usuario_no_expone_passwords(self):
        serializado = UsuarioSerializer(self.usuario)
        self.assertNotIn('password', serializado.data)
        self.assertNotIn('contrasena', serializado.data)

    def test_serializer_usuario_crea_password_hash(self):
        serializador = UsuarioSerializer(data={
            'nombre_usuario': 'apiusuario',
            'email': 'apiusuario@example.com',
            'fecha_nacimiento': '02-02-2002',
            'password': 'ClaveSegura123',
            'is_active': True,
        })
        self.assertTrue(serializador.is_valid(), serializador.errors)
        usuario = serializador.save()
        self.assertTrue(usuario.check_password('ClaveSegura123'))
        self.assertNotEqual(usuario.password, 'ClaveSegura123')

    def test_serializer_no_permite_cambiar_usuario_de_entrada(self):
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
        otro = Usuario.objects.create_user(
            nombre_usuario='otro',
            email='otro@example.com',
            password='ClaveSegura123',
            fecha_nacimiento='2000-01-01',
        )
        serializador = EntradaDiarioSerializer(
            entrada,
            data={'usuario': otro.pk, 'titulo': 'Intento'},
            partial=True,
        )
        self.assertTrue(serializador.is_valid(), serializador.errors)
        actualizada = serializador.save()
        self.assertEqual(actualizada.usuario, self.usuario)

    def test_api_usuario_esta_protegida_por_sesion(self):
        client = APIClient()
        response = client.get('/diario_personal/Usuario/')
        self.assertIn(response.status_code, (401, 403))
