from django.contrib.auth.models import AbstractUser
from django.contrib.auth.base_user import BaseUserManager
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


str_fecha_creacion = "Fecha Creación"
str_fecha_actualizacion = "Fecha Actualización"
str_usuario = "Usuario"
str_entrada ="Entrada"
str_categoria = "Categoria"


class UsuarioManager(BaseUserManager):
    def create_user(self, nombre_usuario, email=None, password=None, **extra_fields):
        if not nombre_usuario:
            raise ValueError('El usuario debe tener un nombre de usuario.')
        email = self.normalize_email(email)
        usuario = self.model(nombre_usuario=nombre_usuario, email=email, **extra_fields)
        usuario.set_password(password)
        usuario.contrasena = usuario.password
        usuario.save(using=self._db)
        return usuario

    def create_superuser(self, nombre_usuario, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError('El superusuario debe tener is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('El superusuario debe tener is_superuser=True.')
        return self.create_user(nombre_usuario, email, password, **extra_fields)


class Usuario(AbstractUser):
    username = None
    password = models.CharField(max_length=128, verbose_name="password", default="")
    nombre_usuario = models.CharField("Usuario", max_length=25, unique=True)
    email = models.EmailField(null=True)
    contrasena = models.CharField(max_length=100, blank=True)
    fecha_nacimiento = models.DateField()
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)

    USERNAME_FIELD = 'nombre_usuario'
    REQUIRED_FIELDS = ['email', 'fecha_nacimiento']

    objects = UsuarioManager()

    def __str__(self):
        return self.nombre_usuario


class Categoria(models.Model):
    nombre = models.CharField("Categoria",max_length=25,null=False)
    descripcion = models.TextField(max_length=100,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)

    def __str__(self):
        return self.nombre


class Etiqueta(models.Model):
    nombre = models.CharField("Etiqueta",max_length=25,null=False)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)

    def __str__(self):
        return self.nombre


class EntradaDiario(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    etiquetas = models.ManyToManyField(Etiqueta, blank=True)
    titulo = models.CharField(max_length=25)
    contenido = models.TextField(max_length=1000)
    fecha = models.DateField()
    hora = models.TimeField()
    estado_animo = models.CharField(max_length=25)
    nivel_importancia = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])
    habilitado = models.BooleanField(default=True)
    created_at = models.DateTimeField(str_fecha_creacion,auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion,auto_now=True)

    def __str__(self):
        return f"{self.titulo} ({self.fecha})"


class HistorialEntrada(models.Model):
    entrada = models.ForeignKey(EntradaDiario, on_delete=models.CASCADE)
    estado_anterior = models.CharField(max_length=25)
    estado_nuevo = models.CharField(max_length=25)
    fecha_cambio = models.DateTimeField(auto_now_add=True)
    comentario = models.TextField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.entrada} : {self.estado_anterior} -> {self.estado_nuevo}"
    
    