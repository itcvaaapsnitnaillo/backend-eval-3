from rest_framework import permissions


class IsOwnerOrganization(permissions.BasePermission):
    """
    Permite el acceso solo si el objeto pertenece a la misma organización
    del usuario autenticado.
    """
    message = "No tiene permiso para acceder a datos de otra organización."

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        user_organization = request.user.userprofile.organization
        return obj.organization == user_organization
    


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Permite el acceso total a Administradores (DELETE). 
    Permite solo lectura a Editores/Lectores.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
            
        if request.user.groups.filter(name='Administrador').exists():
            return True
        
        # Si el método es de solo lectura (GET, HEAD, OPTIONS), permite a los demás
        return request.method in permissions.SAFE_METHODS

class IsEditorOrReadOnly(permissions.BasePermission):
    """
    Permite modificar/crear/ver a Editores/Administradores.
    Permite solo lectura a Lectores.
    """
    def has_permission(self, request, view):
        # Si el método es de solo lectura (GET, HEAD, OPTIONS), permite a todos
        if request.method in permissions.SAFE_METHODS:
            return True

        is_admin = request.user.groups.filter(name='Administrador').exists()
        is_editor = request.user.groups.filter(name='Editor').exists()
        
        return is_admin or is_editor