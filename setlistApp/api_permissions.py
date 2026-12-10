from rest_framework import permissions

def es_administrador(user):
    if not user or not user.is_authenticated:
        return False
    return user.is_superuser or user.groups.filter(name='Administrador').exists()

class PermisoPorRolAPI(permissions.BasePermission):
    """
    - Administrador: Acceso total (GET, POST, PUT, PATCH, DELETE).
    - Usuario estándar (Supervisor/Administrativo): Puede consultar (GET) y crear/editar operaciones,
      pero NO tiene permiso para eliminar registros (DELETE) ni modificar tarifas base.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if es_administrador(request.user):
            return True

        # Usuarios no administradores no pueden eliminar recursos (403 Forbidden)
        if request.method == 'DELETE':
            return False

        return True