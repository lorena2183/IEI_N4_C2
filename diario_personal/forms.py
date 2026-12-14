from django import forms
from django.contrib.auth.hashers import make_password
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import Group, Permission

from .permisos import asignar_grupo_basico
from .models import Usuario, Categoria, Etiqueta, EntradaDiario, HistorialEntrada



FORMATO_FECHA = '%Y-%m-%d'
FORMATO_HORA = '%H:%M'


class UsuarioAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Nombre de usuario'




class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre_usuario', 'email', 'contrasena', 'fecha_nacimiento']
        labels = {
            'nombre_usuario': 'Nombre de usuario',
            'email': 'Correo electrónico',
            'contrasena': 'Contraseña',
            'fecha_nacimiento': 'Fecha de nacimiento',
        }
        widgets = {
            'nombre_usuario': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: lorena25', 'autocomplete': 'off'}),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'correo@ejemplo.cl'}),
            'contrasena': forms.PasswordInput(attrs={
                'class': 'form-control', 'placeholder': 'Contraseña', 'autocomplete': 'new-password'},
                render_value=False),
            'fecha_nacimiento': forms.DateInput(
                format=FORMATO_FECHA, attrs={'class': 'form-control', 'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Se guarda la contraseña (hash) que tenía el usuario antes de editar.
        self._contrasena_anterior = self.instance.contrasena if self.instance.pk else None
        if self.instance.pk:
            self.fields['contrasena'].required = False
            self.fields['contrasena'].help_text = 'Déjala en blanco para mantener la contraseña actual.'

    def clean_nombre_usuario(self):
        nombre = self.cleaned_data['nombre_usuario'].strip()
        repetido = Usuario.objects.filter(nombre_usuario=nombre).exclude(pk=self.instance.pk)
        if repetido.exists():
            raise forms.ValidationError('Ya existe un usuario con ese nombre.')
        return nombre

    def clean_contrasena(self):
        clave = self.cleaned_data.get('contrasena')
        if not clave and self._contrasena_anterior:
            return self._contrasena_anterior   
        return clave

    def save(self, commit=True):
        usuario = super().save(commit=False)
        if usuario.contrasena != self._contrasena_anterior:
            clave = self.cleaned_data['contrasena']
            usuario.set_password(clave)
            usuario.contrasena = usuario.password
        es_nuevo = usuario.pk is None
        if commit:
            usuario.save()
            if es_nuevo and not usuario.is_superuser:
                asignar_grupo_basico(usuario)
        return usuario


class UsuarioRegistroForm(UsuarioForm):
    contrasena_confirmacion = forms.CharField(
        label='Confirmar contraseña',
        required=True,
        widget=forms.PasswordInput(
            attrs={'class': 'form-control', 'autocomplete': 'new-password'}
        ),
    )

    class Meta(UsuarioForm.Meta):
        fields = ['nombre_usuario', 'email', 'contrasena', 'contrasena_confirmacion', 'fecha_nacimiento']

    def clean(self):
        cleaned_data = super().clean()
        clave = cleaned_data.get('contrasena')
        confirmacion = cleaned_data.get('contrasena_confirmacion')
        if clave and confirmacion and clave != confirmacion:
            self.add_error('contrasena_confirmacion', 'Las contraseñas no coinciden.')
        return cleaned_data



class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']
        labels = {'nombre': 'Nombre', 'descripcion': 'Descripción'}
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: Personal'}),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3, 'placeholder': 'Describe la categoría...'}),
        }




class EtiquetaForm(forms.ModelForm):
    class Meta:
        model = Etiqueta
        fields = ['nombre']
        labels = {'nombre': 'Nombre'}
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: viaje'}),
        }



class EntradaDiarioForm(forms.ModelForm):
    class Meta:
        model = EntradaDiario
        fields = ['categoria', 'etiquetas', 'titulo', 'contenido',
                  'fecha', 'hora', 'estado_animo', 'nivel_importancia']
        labels = {
            'categoria': 'Categoría',
            'etiquetas': 'Etiquetas',
            'titulo': 'Título',
            'contenido': 'Contenido',
            'fecha': 'Fecha',
            'hora': 'Hora',
            'estado_animo': 'Estado de ánimo',
            'nivel_importancia': 'Nivel de importancia',
        }
        widgets = {
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'etiquetas': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 4}),
            'titulo': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Título de tu entrada'}),
            'contenido': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 4, 'placeholder': 'Escribe aquí lo que quieres recordar...'}),
            'fecha': forms.DateInput(
                format=FORMATO_FECHA, attrs={'class': 'form-control', 'type': 'date'}),
            'hora': forms.TimeInput(
                format=FORMATO_HORA, attrs={'class': 'form-control', 'type': 'time'}),
            'estado_animo': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: Feliz, Tranquila, Cansada'}),
            'nivel_importancia': forms.NumberInput(attrs={
                'class': 'form-control', 'min': 1, 'max': 5, 'placeholder': '1 a 5'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['categoria'].empty_label = '- Selecciona una opción -'




class HistorialEntradaForm(forms.ModelForm):
    class Meta:
        model = HistorialEntrada
        fields = ['entrada', 'estado_anterior', 'estado_nuevo', 'comentario']
        labels = {
            'entrada': 'Entrada',
            'estado_anterior': 'Estado anterior',
            'estado_nuevo': 'Estado nuevo',
            'comentario': 'Comentario',
        }
        widgets = {
            'entrada': forms.Select(attrs={'class': 'form-select'}),
            'estado_anterior': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: Triste'}),
            'estado_nuevo': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: Tranquila'}),
            'comentario': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3, 'placeholder': 'Comentario (opcional)'}),
        }

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['entrada'].empty_label = '- Selecciona una entrada -'
        # Solo se pueden elegir entradas del usuario que inició sesión.
        if usuario is not None:
            self.fields['entrada'].queryset = EntradaDiario.objects.filter(usuario=usuario)


class CambiarEstadoForm(forms.ModelForm):
    class Meta:
        model = EntradaDiario
        fields = ['habilitado']


class FormularioGrupo(forms.ModelForm):
    permissions = forms.ModelMultipleChoiceField(
        queryset=Permission.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )
    usuarios = forms.ModelMultipleChoiceField(
        queryset=Usuario.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = Group
        fields = ['name', 'permissions']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields['usuarios'].initial = self.instance.user_set.all()

    def save(self, commit=True):
        grupo = super().save(commit=commit)
        if commit:
            grupo.user_set.set(self.cleaned_data['usuarios'])
        return grupo
