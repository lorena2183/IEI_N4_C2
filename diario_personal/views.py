from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView,
)
from rest_framework import viewsets
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import DjangoModelPermissions

from .models import Usuario
from .models import Categoria
from .models import Etiqueta
from .models import EntradaDiario
from .models import HistorialEntrada

from .serializer import UsuarioSerializer
from .serializer import CategoriaSerializer
from .serializer import EtiquetaSerializer
from .serializer import EntradaDiarioSerializer
from .serializer import HistorialEntradaSerializer


from .forms import UsuarioForm
from .forms import UsuarioRegistroForm
from .forms import CategoriaForm
from .forms import EtiquetaForm
from .forms import EntradaDiarioForm
from .forms import HistorialEntradaForm
from .forms import CambiarEstadoForm, FormularioGrupo
from .permisos import asignar_grupo_basico



def inicio(request):
    """Pantalla de bienvenida. Es la única vista pública de la aplicación."""
    if request.user.is_authenticated:
        return redirect('entrada_lista')

    error = None
    if request.method == 'POST':
        nombre = (
            request.POST.get('nombre_usuario')
            or request.POST.get('username')
            or ''
        ).strip()
        clave = request.POST.get('contrasena') or request.POST.get('password', '')
        usuario = authenticate(request, nombre_usuario=nombre, password=clave)
        if usuario is not None:
            login(request, usuario)
            request.session['usuario_id'] = usuario.id
            return redirect('entrada_lista')
        error = 'Usuario o contraseña incorrectos. Intenta de nuevo 🌷'

    return render(request, 'diario_personal/inicio.html', {'error': error})


@require_POST
def salir(request):
    logout(request)
    return redirect('inicio')



class CrudMixin(LoginRequiredMixin, PermissionRequiredMixin):
    """
    - Exige haber iniciado sesión (si no, vuelve a la bienvenida).
    - Entrega a los templates el usuario de la sesión, el título de la
      página y la URL del botón "Cancelar / Volver".
    """
    titulo_pagina = ''
    url_cancelar = None

    def dispatch(self, request, *args, **kwargs):
        self.usuario_sesion = request.user
        return super().dispatch(request, *args, **kwargs)

    def get_permission_required(self):
        nombre = self.__class__.__name__.lower()
        if 'create' in nombre:
            accion = 'add'
        elif 'delete' in nombre:
            accion = 'delete'
        elif 'update' in nombre or 'editar' in nombre or 'cambiar' in nombre:
            accion = 'change'
        else:
            accion = 'view'
        return [f'{self.model._meta.app_label}.{accion}_{self.model._meta.model_name}']


    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['usuario_sesion'] = self.usuario_sesion
        contexto['titulo_pagina'] = self.titulo_pagina
        contexto['url_cancelar'] = self.url_cancelar
        return contexto


PLANTILLA_FORM = 'diario_personal/form_crud.html'
PLANTILLA_ELIMINAR = 'diario_personal/confirmar_eliminar.html'



class UsuarioPropioMixin:
    """Cada usuario solo puede ver, editar o eliminar SU propia cuenta."""
    def get_queryset(self):
        return Usuario.objects.filter(pk=self.usuario_sesion.pk)


class UsuarioListView(CrudMixin, UsuarioPropioMixin, ListView):
    model = Usuario
    template_name = 'diario_personal/usuarios/usuario_lista.html'
    context_object_name = 'usuarios'
    ordering = ['nombre_usuario']
    titulo_pagina = 'Usuarios'


class UsuarioDetailView(CrudMixin, UsuarioPropioMixin, DetailView):
    model = Usuario
    template_name = 'diario_personal/usuarios/usuario_detalle.html'
    context_object_name = 'usuario'
    titulo_pagina = 'Detalle del usuario'


class UsuarioCreateView(CrudMixin, SuccessMessageMixin, CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('usuario_lista')
    success_message = 'Usuario creado correctamente 🌷'
    titulo_pagina = 'Nuevo usuario'
    url_cancelar = reverse_lazy('usuario_lista')


class UsuarioUpdateView(CrudMixin, UsuarioPropioMixin, SuccessMessageMixin, UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('usuario_lista')
    success_message = 'Usuario actualizado correctamente ✨'
    titulo_pagina = 'Editar usuario'
    url_cancelar = reverse_lazy('usuario_lista')


class UsuarioDeleteView(CrudMixin, UsuarioPropioMixin, DeleteView):
    model = Usuario
    template_name = PLANTILLA_ELIMINAR
    success_url = reverse_lazy('inicio')      # al borrar su cuenta vuelve a la bienvenida
    titulo_pagina = 'Eliminar mi cuenta'
    url_cancelar = reverse_lazy('usuario_lista')

    def form_valid(self, form):
        respuesta = super().form_valid(form)
        self.request.session.flush()          # la cuenta ya no existe: se cierra la sesión
        return respuesta



class CategoriaListView(CrudMixin, ListView):
    model = Categoria
    template_name = 'diario_personal/categorias/categoria_lista.html'
    context_object_name = 'categorias'
    ordering = ['nombre']
    titulo_pagina = 'Categorías'


class CategoriaDetailView(CrudMixin, DetailView):
    model = Categoria
    template_name = 'diario_personal/categorias/categoria_detalle.html'
    context_object_name = 'categoria'
    titulo_pagina = 'Detalle de la categoría'


class CategoriaCreateView(CrudMixin, SuccessMessageMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('categoria_lista')
    success_message = 'Categoría creada correctamente 🌷'
    titulo_pagina = 'Nueva categoría'
    url_cancelar = reverse_lazy('categoria_lista')


class CategoriaUpdateView(CrudMixin, SuccessMessageMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('categoria_lista')
    success_message = 'Categoría actualizada correctamente ✨'
    titulo_pagina = 'Editar categoría'
    url_cancelar = reverse_lazy('categoria_lista')


class CategoriaDeleteView(CrudMixin, SuccessMessageMixin, DeleteView):
    model = Categoria
    template_name = PLANTILLA_ELIMINAR
    success_url = reverse_lazy('categoria_lista')
    success_message = 'Categoría eliminada correctamente'
    titulo_pagina = 'Eliminar categoría'
    url_cancelar = reverse_lazy('categoria_lista')



class EtiquetaListView(CrudMixin, ListView):
    model = Etiqueta
    template_name = 'diario_personal/etiquetas/etiqueta_lista.html'
    context_object_name = 'etiquetas'
    ordering = ['nombre']
    titulo_pagina = 'Etiquetas'


class EtiquetaDetailView(CrudMixin, DetailView):
    model = Etiqueta
    template_name = 'diario_personal/etiquetas/etiqueta_detalle.html'
    context_object_name = 'etiqueta'
    titulo_pagina = 'Detalle de la etiqueta'


class EtiquetaCreateView(CrudMixin, SuccessMessageMixin, CreateView):
    model = Etiqueta
    form_class = EtiquetaForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('etiqueta_lista')
    success_message = 'Etiqueta creada correctamente 🌷'
    titulo_pagina = 'Nueva etiqueta'
    url_cancelar = reverse_lazy('etiqueta_lista')


class EtiquetaUpdateView(CrudMixin, SuccessMessageMixin, UpdateView):
    model = Etiqueta
    form_class = EtiquetaForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('etiqueta_lista')
    success_message = 'Etiqueta actualizada correctamente ✨'
    titulo_pagina = 'Editar etiqueta'
    url_cancelar = reverse_lazy('etiqueta_lista')


class EtiquetaDeleteView(CrudMixin, SuccessMessageMixin, DeleteView):
    model = Etiqueta
    template_name = PLANTILLA_ELIMINAR
    success_url = reverse_lazy('etiqueta_lista')
    success_message = 'Etiqueta eliminada correctamente'
    titulo_pagina = 'Eliminar etiqueta'
    url_cancelar = reverse_lazy('etiqueta_lista')



class EntradaQuerysetMixin:
    def get_queryset(self):
        return (EntradaDiario.objects
                .filter(usuario=self.usuario_sesion)
                .select_related('categoria')
                .prefetch_related('etiquetas')
                .order_by('-fecha', '-hora'))


class EntradaListView(CrudMixin, EntradaQuerysetMixin, ListView):
    model = EntradaDiario
    template_name = 'diario_personal/entradas/entrada_lista.html'
    context_object_name = 'entradas'
    titulo_pagina = 'Mi diario'


class EntradaDetailView(CrudMixin, EntradaQuerysetMixin, DetailView):
    model = EntradaDiario
    template_name = 'diario_personal/entradas/entrada_detalle.html'
    context_object_name = 'entrada'
    titulo_pagina = 'Detalle de la entrada'


class EntradaCreateView(CrudMixin, SuccessMessageMixin, CreateView):
    model = EntradaDiario
    form_class = EntradaDiarioForm
    template_name = 'diario_personal/entradas/entradas_form.html'
    success_url = reverse_lazy('entrada_lista')
    success_message = 'Entrada guardada en tu diario 🌷'
    titulo_pagina = 'Nueva entrada'
    url_cancelar = reverse_lazy('entrada_lista')

    def form_valid(self, form):
        form.instance.usuario = self.usuario_sesion   # el usuario sale de la sesión
        return super().form_valid(form)


class EntradaUpdateView(CrudMixin, EntradaQuerysetMixin, SuccessMessageMixin, UpdateView):
    model = EntradaDiario
    form_class = EntradaDiarioForm
    template_name = 'diario_personal/entradas/entradas_form.html'
    success_url = reverse_lazy('entrada_lista')
    success_message = 'Entrada actualizada correctamente ✨'
    titulo_pagina = 'Editar entrada'
    url_cancelar = reverse_lazy('entrada_lista')


class EntradaDeleteView(CrudMixin, EntradaQuerysetMixin, SuccessMessageMixin, DeleteView):
    model = EntradaDiario
    template_name = PLANTILLA_ELIMINAR
    success_url = reverse_lazy('entrada_lista')
    success_message = 'Entrada eliminada correctamente'
    titulo_pagina = 'Eliminar entrada'
    url_cancelar = reverse_lazy('entrada_lista')




class HistorialQuerysetMixin:
    def get_queryset(self):
        return (HistorialEntrada.objects
                .filter(entrada__usuario=self.usuario_sesion)
                .select_related('entrada')
                .order_by('-fecha_cambio'))


class HistorialFormMixin:
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['usuario'] = self.usuario_sesion   # limita el select de entradas
        return kwargs


class HistorialListView(CrudMixin, HistorialQuerysetMixin, ListView):
    model = HistorialEntrada
    template_name = 'diario_personal/historial/historial_lista.html'
    context_object_name = 'historial'
    titulo_pagina = 'Historial'


class HistorialDetailView(CrudMixin, HistorialQuerysetMixin, DetailView):
    model = HistorialEntrada
    template_name = 'diario_personal/historial/historial_detalle.html'
    context_object_name = 'cambio'
    titulo_pagina = 'Detalle del cambio'


class HistorialCreateView(CrudMixin, HistorialFormMixin, SuccessMessageMixin, CreateView):
    model = HistorialEntrada
    form_class = HistorialEntradaForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('historial_lista')
    success_message = 'Cambio registrado en el historial 🌷'
    titulo_pagina = 'Nuevo cambio de estado'
    url_cancelar = reverse_lazy('historial_lista')


class HistorialUpdateView(CrudMixin, HistorialQuerysetMixin, HistorialFormMixin,
                          SuccessMessageMixin, UpdateView):
    model = HistorialEntrada
    form_class = HistorialEntradaForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('historial_lista')
    success_message = 'Cambio actualizado correctamente ✨'
    titulo_pagina = 'Editar cambio de estado'
    url_cancelar = reverse_lazy('historial_lista')


class HistorialDeleteView(CrudMixin, HistorialQuerysetMixin, SuccessMessageMixin, DeleteView):
    model = HistorialEntrada
    template_name = PLANTILLA_ELIMINAR
    success_url = reverse_lazy('historial_lista')
    success_message = 'Cambio eliminado correctamente'
    titulo_pagina = 'Eliminar cambio de estado'
    url_cancelar = reverse_lazy('historial_lista')


class CambiarEstadoView(CrudMixin, EntradaQuerysetMixin, UpdateView):
    model = EntradaDiario
    form_class = CambiarEstadoForm
    http_method_names = ['post']          # solo se usa desde el boton de la lista

    def form_valid(self, form):
        habilitado_antes = form.initial.get('habilitado')
        entrada = form.save()
        if habilitado_antes != entrada.habilitado:
            HistorialEntrada.objects.create(
                entrada=entrada,
                estado_anterior='Habilitada' if habilitado_antes else 'Deshabilitada',
                estado_nuevo='Habilitada' if entrada.habilitado else 'Deshabilitada',
                comentario='Cambio de estado desde la lista de entradas.',
            )
        return redirect('entrada_lista')

    def form_invalid(self, form):
        return redirect('entrada_lista')


class GrupoBaseMixin(LoginRequiredMixin, PermissionRequiredMixin):
    model = Group


class ListadoGrupos(GrupoBaseMixin, ListView):
    permission_required = 'auth.view_group'
    template_name = 'diario_personal/grupos/lista_grupos.html'
    context_object_name = 'grupos'


class CrearGrupo(GrupoBaseMixin, CreateView):
    permission_required = 'auth.add_group'
    form_class = FormularioGrupo
    template_name = 'diario_personal/grupos/formulario_grupo.html'
    success_url = reverse_lazy('grupo_lista')


class ActualizarGrupo(GrupoBaseMixin, UpdateView):
    permission_required = 'auth.change_group'
    form_class = FormularioGrupo
    template_name = 'diario_personal/grupos/formulario_grupo.html'
    success_url = reverse_lazy('grupo_lista')


class EliminarGrupo(GrupoBaseMixin, DeleteView):
    permission_required = 'auth.delete_group'
    template_name = 'diario_personal/grupos/eliminar_grupo.html'
    success_url = reverse_lazy('grupo_lista')


def registro(request):
    if request.method == 'POST':
        form = UsuarioRegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            asignar_grupo_basico(usuario)   # sin esto el usuario nuevo recibe 403 en todo
            login(request, usuario)
            request.session['usuario_id'] = usuario.id
            messages.success(request, 'Registro exitoso. ¡Bienvenido!')
            return redirect('entrada_lista')
        messages.error(request, 'No ha sido posible registrarlo. Revisa los campos.')
    else:
        form = UsuarioRegistroForm()
    return render(request, 'registration/registro.html', {'form': form})


def error_403(request, exception=None):
    return render(request, 'diario_personal/403.html', status=403)


def error_404(request, exception=None):
    return render(request, 'diario_personal/404.html', status=404)



class UsuarioViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [DjangoModelPermissions]
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

    def get_queryset(self):
        if self.request.user.is_superuser:
            return Usuario.objects.all()
        return Usuario.objects.filter(pk=self.request.user.pk)

    def perform_create(self, serializer):
        serializer.save()


class CategoriaViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [DjangoModelPermissions]
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class EtiquetaViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [DjangoModelPermissions]
    queryset = Etiqueta.objects.all()
    serializer_class = EtiquetaSerializer


class EntradaDiarioViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [DjangoModelPermissions]
    queryset = EntradaDiario.objects.all()
    serializer_class = EntradaDiarioSerializer

    def get_queryset(self):
        return EntradaDiario.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


class HistorialEntradaViewSet(viewsets.ModelViewSet):
    authentication_classes = [SessionAuthentication]
    permission_classes = [DjangoModelPermissions]
    queryset = HistorialEntrada.objects.all()
    serializer_class = HistorialEntradaSerializer

    def get_queryset(self):
        return HistorialEntrada.objects.filter(entrada__usuario=self.request.user)
