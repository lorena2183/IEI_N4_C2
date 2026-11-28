from django.contrib.auth.hashers import check_password, make_password
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView,
)
from rest_framework import viewsets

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

# Los formularios viven en forms.py (no se definen aquí)
from .forms import UsuarioForm
from .forms import CategoriaForm
from .forms import EtiquetaForm
from .forms import EntradaDiarioForm
from .forms import HistorialEntradaForm


# ======================================================
#  VISTA PÚBLICA: bienvenida (login contra la tabla Usuario)
# ======================================================
def inicio(request):
    """Pantalla de bienvenida. Es la ÚNICA vista pública de la aplicación."""
    if request.session.get('usuario_id'):
        return redirect('entrada_lista')

    error = None
    if request.method == 'POST':
        nombre = request.POST.get('nombre_usuario', '').strip()
        clave = request.POST.get('contrasena', '')
        usuario = Usuario.objects.filter(nombre_usuario=nombre).first()

        valido = False
        if usuario:
            if check_password(clave, usuario.contrasena):
                valido = True
            elif usuario.contrasena == clave:
                # Usuario antiguo con contraseña en texto plano: se migra a hash.
                usuario.contrasena = make_password(clave)
                usuario.save(update_fields=['contrasena'])
                valido = True

        if valido:
            request.session['usuario_id'] = usuario.id
            return redirect('entrada_lista')
        error = 'Usuario o contraseña incorrectos. Intenta de nuevo 🌷'

    return render(request, 'diario_personal/inicio.html', {'error': error})


def salir(request):
    request.session.flush()
    return redirect('inicio')


# ======================================================
#  MIXIN BASE para todas las vistas privadas
# ======================================================
class CrudMixin:
    """
    - Exige haber iniciado sesión (si no, vuelve a la bienvenida).
    - Entrega a los templates el usuario de la sesión, el título de la
      página y la URL del botón "Cancelar / Volver".
    """
    titulo_pagina = ''
    url_cancelar = None

    def dispatch(self, request, *args, **kwargs):
        usuario_id = request.session.get('usuario_id')
        self.usuario_sesion = Usuario.objects.filter(id=usuario_id).first() if usuario_id else None
        if self.usuario_sesion is None:       # sin sesión o usuario eliminado
            request.session.flush()
            return redirect('inicio')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['usuario_sesion'] = self.usuario_sesion
        contexto['titulo_pagina'] = self.titulo_pagina
        contexto['url_cancelar'] = self.url_cancelar
        return contexto


PLANTILLA_FORM = 'diario_personal/form_generico.html'
PLANTILLA_ELIMINAR = 'diario_personal/confirmar_eliminar.html'


# ======================================================
#  USUARIO
# ======================================================
class UsuarioListView(CrudMixin, ListView):
    model = Usuario
    template_name = 'diario_personal/usuarios/usuario_lista.html'
    context_object_name = 'usuarios'
    ordering = ['nombre_usuario']
    titulo_pagina = 'Usuarios'


class UsuarioDetailView(CrudMixin, DetailView):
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


class UsuarioUpdateView(CrudMixin, SuccessMessageMixin, UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = PLANTILLA_FORM
    success_url = reverse_lazy('usuario_lista')
    success_message = 'Usuario actualizado correctamente ✨'
    titulo_pagina = 'Editar usuario'
    url_cancelar = reverse_lazy('usuario_lista')


class UsuarioDeleteView(CrudMixin, SuccessMessageMixin, DeleteView):
    model = Usuario
    template_name = PLANTILLA_ELIMINAR
    success_url = reverse_lazy('usuario_lista')
    success_message = 'Usuario eliminado correctamente'
    titulo_pagina = 'Eliminar usuario'
    url_cancelar = reverse_lazy('usuario_lista')


# ======================================================
#  CATEGORÍA
# ======================================================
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


# ======================================================
#  ETIQUETA
# ======================================================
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


# ======================================================
#  ENTRADA DE DIARIO (cada usuario solo ve y modifica SUS entradas)
# ======================================================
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


# ======================================================
#  HISTORIAL DE ENTRADA (solo el historial de las entradas del usuario)
# ======================================================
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


# ======================================================
#  API REST (sin cambios)
# ======================================================
class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class EtiquetaViewSet(viewsets.ModelViewSet):
    queryset = Etiqueta.objects.all()
    serializer_class = EtiquetaSerializer


class EntradaDiarioViewSet(viewsets.ModelViewSet):
    queryset = EntradaDiario.objects.all()
    serializer_class = EntradaDiarioSerializer


class HistorialEntradaViewSet(viewsets.ModelViewSet):
    queryset = HistorialEntrada.objects.all()
    serializer_class = HistorialEntradaSerializer
