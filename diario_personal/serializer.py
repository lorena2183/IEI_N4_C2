from rest_framework import serializers

from .models import Usuario
from .models import Categoria
from .models import Etiqueta
from .models import EntradaDiario
from .models import HistorialEntrada

class UsuarioSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=False,
        trim_whitespace=False,
        min_length=8,
    )

    class Meta:
        model = Usuario
        fields = [
            'id', 'nombre_usuario', 'email', 'fecha_nacimiento',
            'password', 'is_active', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'is_active', 'created_at', 'updated_at']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        usuario = Usuario.objects.create_user(
            password=password,
            **validated_data,
        )
        return usuario

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for campo, valor in validated_data.items():
            setattr(instance, campo, valor)
        if password:
            instance.set_password(password)
            instance.contrasena = instance.password
        instance.save()
        return instance


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = ['id', 'nombre', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class EntradaDiarioSerializer(serializers.ModelSerializer):
    usuario = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = EntradaDiario
        fields = [
            'id', 'usuario', 'categoria', 'etiquetas', 'titulo', 'contenido',
            'fecha', 'hora', 'estado_animo', 'nivel_importancia', 'habilitado',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'usuario', 'created_at', 'updated_at']

class HistorialEntradaSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistorialEntrada
        fields = [
            'id', 'entrada', 'estado_anterior', 'estado_nuevo',
            'fecha_cambio', 'comentario',
        ]
        read_only_fields = ['id', 'fecha_cambio']

    def validate_entrada(self, entrada):
        request = self.context.get('request')
        if request is not None and entrada.usuario_id != getattr(request.user, 'id', None):
            raise serializers.ValidationError(
                'No puedes registrar cambios sobre entradas de otro usuario.'
            )
        return entrada
       