from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    mensajes_http = {
        400: "Solicitud inválida. Verifica los datos enviados.",
        401: "No autorizado. Token JWT ausente, inválido o expirado.",
        403: "Acceso denegado. Tu rol no tiene permisos para realizar esta acción.",
        404: "El recurso solicitado no existe en la base de datos.",
        405: "Método HTTP no permitido en este endpoint.",
        429: "Demasiadas peticiones. Intenta nuevamente más tarde.",
    }

    if response is not None:
        codigo = response.status_code
        return Response({
            "exito": False,
            "codigo_http": codigo,
            "mensaje": mensajes_http.get(codigo, "Error en la solicitud."),
            "detalle": response.data
        }, status=codigo)

    return Response({
        "exito": False,
        "codigo_http": 500,
        "mensaje": "Error interno del servidor.",
        "detalle": "Ocurrió un problema inesperado al procesar la operación."
    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)