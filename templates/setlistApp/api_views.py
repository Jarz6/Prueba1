import uuid
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Banda
from cobrosApp.models import TarifaRocola, TicketReproduccion
from .serializers import (
    BandaAdminSerializer, BandaUsuarioSerializer,
    TarifaAdminSerializer, TarifaUsuarioSerializer,
    TicketAdminSerializer, TicketUsuarioSerializer
)
from .api_permissions import PermisoPorRolAPI, es_administrador

class BandaViewSet(viewsets.ModelViewSet):
    queryset = Banda.objects.all().select_related('estilo')
    permission_classes = [PermisoPorRolAPI]

    def get_serializer_class(self):
        if es_administrador(self.request.user):
            return BandaAdminSerializer
        return BandaUsuarioSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"exito": True, "mensaje": f"Banda '{instance.nombre}' eliminada correctamente."},
            status=status.HTTP_200_OK
        )


class TarifaViewSet(viewsets.ModelViewSet):
    queryset = TarifaRocola.objects.all()
    permission_classes = [PermisoPorRolAPI]

    def get_serializer_class(self):
        if es_administrador(self.request.user):
            return TarifaAdminSerializer
        return TarifaUsuarioSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"exito": True, "mensaje": f"Tarifa '{instance.modo_reproduccion}' eliminada correctamente."},
            status=status.HTTP_200_OK
        )


class TicketReproduccionViewSet(viewsets.ModelViewSet):
    queryset = TicketReproduccion.objects.all().select_related('cancion', 'banda', 'tarifa', 'usuario').order_by('-fecha_solicitud')
    permission_classes = [PermisoPorRolAPI]

    def get_serializer_class(self):
        if es_administrador(self.request.user):
            return TicketAdminSerializer
        return TicketUsuarioSerializer

    def get_queryset(self):
        # Si es Administrador ve todos los tickets; si es Usuario estándar, solo ve sus propios tickets
        if es_administrador(self.request.user):
            return super().get_queryset()
        return super().get_queryset().filter(usuario=self.request.user)

    def perform_create(self, serializer):
        tarifa = serializer.validated_data['tarifa']
        codigo = f"TCK-{uuid.uuid4().hex[:6].upper()}"
        serializer.save(
            usuario=self.request.user,
            codigo_ticket=codigo,
            monto_cobrado=tarifa.precio_base
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"exito": True, "mensaje": f"Ticket '{instance.codigo_ticket}' anulado y eliminado."},
            status=status.HTTP_200_OK
        )