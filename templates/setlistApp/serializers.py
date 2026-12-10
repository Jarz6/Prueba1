from rest_framework import serializers
from .models import Banda, Cancion, Estilo
from cobrosApp.models import TarifaRocola, TicketReproduccion

# --- MANTENEDOR 1: BANDAS ---
class BandaAdminSerializer(serializers.ModelSerializer):
    estilo_nombre = serializers.CharField(source='estilo.nombre', read_only=True)
    total_canciones = serializers.IntegerField(source='repertorio.count', read_only=True)

    class Meta:
        model = Banda
        fields = ['id', 'nombre', 'album', 'estilo', 'estilo_nombre', 'imagen', 'total_canciones']

class BandaUsuarioSerializer(serializers.ModelSerializer):
    estilo_nombre = serializers.CharField(source='estilo.nombre', read_only=True)

    class Meta:
        model = Banda
        # Solo campos públicos del catálogo
        fields = ['id', 'nombre', 'album', 'estilo', 'estilo_nombre']


# --- MANTENEDOR 2: TARIFAS ---
class TarifaAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = TarifaRocola
        fields = ['id', 'modo_reproduccion', 'duracion_minutos', 'precio_base']

class TarifaUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = TarifaRocola
        # Oculta el campo financiero 'precio_base' al perfil usuario
        fields = ['id', 'modo_reproduccion', 'duracion_minutos']


# --- TRANSACCIÓN DEL NEGOCIO: TICKETS DE REPRODUCCIÓN ---
class TicketAdminSerializer(serializers.ModelSerializer):
    banda_nombre = serializers.CharField(source='banda.nombre', read_only=True)
    cancion_titulo = serializers.CharField(source='cancion.titulo', read_only=True)
    usuario_username = serializers.CharField(source='usuario.username', read_only=True)
    usuario_email = serializers.EmailField(source='usuario.email', read_only=True)

    class Meta:
        model = TicketReproduccion
        fields = [
            'id', 'codigo_ticket', 'cancion', 'cancion_titulo',
            'banda', 'banda_nombre', 'tarifa', 'usuario',
            'usuario_username', 'usuario_email', 'fecha_solicitud',
            'monto_cobrado', 'estado'
        ]
        read_only_fields = ['codigo_ticket', 'usuario', 'fecha_solicitud', 'monto_cobrado']

    def validate(self, data):
        cancion = data.get('cancion')
        banda = data.get('banda')
        if self.instance is None:  # Validación al crear (POST)
            if not cancion and not banda:
                raise serializers.ValidationError("Debes enviar una 'cancion' o una 'banda' (álbum).")
            if cancion and banda:
                raise serializers.ValidationError("Selecciona solo una opción: 'cancion' o 'banda', no ambas.")
        return data

class TicketUsuarioSerializer(serializers.ModelSerializer):
    banda_nombre = serializers.CharField(source='banda.nombre', read_only=True)
    cancion_titulo = serializers.CharField(source='cancion.titulo', read_only=True)

    class Meta:
        model = TicketReproduccion
        # Oculta 'monto_cobrado' (dato financiero) y 'usuario_email' (correo privado)
        fields = [
            'id', 'codigo_ticket', 'cancion', 'cancion_titulo',
            'banda', 'banda_nombre', 'tarifa', 'fecha_solicitud', 'estado'
        ]
        read_only_fields = ['codigo_ticket', 'fecha_solicitud']

    def validate(self, data):
        cancion = data.get('cancion')
        banda = data.get('banda')
        if self.instance is None:
            if not cancion and not banda:
                raise serializers.ValidationError("Debes enviar una 'cancion' o una 'banda' (álbum).")
            if cancion and banda:
                raise serializers.ValidationError("Selecciona solo una opción: 'cancion' o 'banda', no ambas.")
        return data