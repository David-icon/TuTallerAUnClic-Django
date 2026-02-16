from rest_framework import serializers
<<<<<<< HEAD
from .models import Taller, Lavadero, Servicio, Resena, Cita, HistorialReparacion

from django.contrib.auth.models import User
from django.db.models import Avg
=======
from .models import Taller, Lavadero, Servicio, Reseña, Cita, HistorialReparacion
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

class ServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servicio
        fields = '__all__'

class TallerSerializer(serializers.ModelSerializer):
    """Serializer para Taller (usado tanto en web como en móvil)"""
<<<<<<< HEAD
=======
    # Aceptamos IDs de servicios
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    servicios = serializers.PrimaryKeyRelatedField(
        queryset=Servicio.objects.all(),
        many=True,
        required=False
    )

    class Meta:
        model = Taller
        fields = '__all__'
<<<<<<< HEAD
        read_only_fields = ('usuario',)

    def to_representation(self, instance):
        """Personaliza la representación para devolver URL completa de imagen"""
        representation = super().to_representation(instance)
        if instance.imagen:
            representation['imagen'] = instance.imagen.url
        return representation

    def create(self, validated_data):
=======
        read_only_fields = ('usuario',)  # El usuario se asigna automáticamente si está autenticado

    def create(self, validated_data):
        # Sacamos los servicios de la data
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        servicios = validated_data.pop('servicios', [])
        taller = Taller.objects.create(**validated_data)
        taller.servicios.set(servicios)
        return taller

    def update(self, instance, validated_data):
        servicios = validated_data.pop('servicios', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if servicios is not None:
            instance.servicios.set(servicios)
        return instance

class LavaderoSerializer(serializers.ModelSerializer):
    """Serializer para Lavadero (usado tanto en web como en móvil)"""
<<<<<<< HEAD
=======
    # Aceptamos IDs de servicios
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    servicios = serializers.PrimaryKeyRelatedField(
        queryset=Servicio.objects.all(),
        many=True,
        required=False
    )

    class Meta:
        model = Lavadero
        fields = '__all__'
        read_only_fields = ('usuario',)

<<<<<<< HEAD
    def to_representation(self, instance):
        """Personaliza la representación para devolver URL completa de imagen"""
        representation = super().to_representation(instance)
        if instance.imagen:
            representation['imagen'] = instance.imagen.url
        return representation

    def create(self, validated_data):
=======
    def create(self, validated_data):
        # Sacamos los servicios de la data
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        servicios = validated_data.pop('servicios', [])
        lavadero = Lavadero.objects.create(**validated_data)
        lavadero.servicios.set(servicios)
        return lavadero

    def update(self, instance, validated_data):
        servicios = validated_data.pop('servicios', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if servicios is not None:
            instance.servicios.set(servicios)
        return instance

<<<<<<< HEAD
class ResenaSerializer(serializers.ModelSerializer):
    usuarioId = serializers.IntegerField(source='usuario.id', read_only=True)
    usuarioNombre = serializers.CharField(source='usuario.nombre', read_only=True)

    class Meta:
        model = Resena
        fields = [
            'id',
            'usuarioId',
            'usuarioNombre',
            'usuario',
            'taller',
            'lavadero',
            'cita',
            'calificacion',
            'comentario',
            'fecha'
        ]
        read_only_fields = ['usuario', 'fecha']

    def validate(self, data):
        cita = data.get("cita")
        taller = data.get("taller")
        lavadero = data.get("lavadero")

        # 🛑 CITA OBLIGATORIA
        if not cita:
            raise serializers.ValidationError({
                "cita": "La reseña debe estar asociada a una cita"
            })

        # 🛑 DEBE EXISTIR TALLER O LAVADERO
        if not taller and not lavadero:
            raise serializers.ValidationError(
                "Debe indicar un taller o un lavadero"
            )

        # 🛑 NO AMBOS
        if taller and lavadero:
            raise serializers.ValidationError(
                "No puede indicar taller y lavadero al mismo tiempo"
            )

        return data

class CitaSerializer(serializers.ModelSerializer):

    nombre_negocio = serializers.SerializerMethodField()
    tiene_resena = serializers.SerializerMethodField()
    calificacion = serializers.SerializerMethodField()

    class Meta:
        model = Cita
        fields = [
            "id",
            "nombre_negocio",
            "fecha",
            "hora",
            "descripcion",
            "estado",
            "comentario_taller",
            "taller_id",
            "lavadero_id",
            "tiene_resena",
            "calificacion",
        ]

    def get_nombre_negocio(self, obj):
        if obj.taller:
            return obj.taller.nombre
        if obj.lavadero:
            return obj.lavadero.nombre
        return ""

    def get_tiene_resena(self, obj):
        return Resena.objects.filter(cita=obj).exists()

    def get_calificacion(self, obj):
        resena = Resena.objects.filter(cita=obj).first()
        return resena.calificacion if resena else None

class HistorialReparacionSerializer(serializers.ModelSerializer):
    nombre_negocio = serializers.CharField(source='taller', read_only=True)
    servicio = serializers.CharField(source='descripcion', read_only=True)

    class Meta:
        model = HistorialReparacion
        fields = [
            'id',
            'nombre_negocio',   # <- lo que Android muestra como taller
            'fecha',
            'servicio'          # <- descripción
        ]
        
        


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    telefono = serializers.CharField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'telefono']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user
=======
class ReseñaSerializer(serializers.ModelSerializer):
    """Serializer para Reseñas"""
    class Meta:
        model = Reseña
        fields = '__all__'
        read_only_fields = ('usuario', 'fecha')

class CitaSerializer(serializers.ModelSerializer):
    """Serializer para Citas (usado tanto en web como en móvil)"""
    class Meta:
        model = Cita
        fields = '__all__'
        read_only_fields = ('usuario',)

class HistorialReparacionSerializer(serializers.ModelSerializer):
    """Serializer para Historial de Reparaciones"""
    class Meta:
        model = HistorialReparacion
        fields = '__all__'
        read_only_fields = ('usuario',)
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
