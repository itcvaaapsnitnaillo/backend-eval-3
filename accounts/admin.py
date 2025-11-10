# accounts/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Organization, UserProfile, Module


# A. Inline para UserProfile (Mostrar el perfil en el formulario del usuario)
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False


# B. Extender el UserAdmin para incluir el perfil
class CustomUserAdmin(UserAdmin):
    # Aquí se añade el inline (el perfil)
    inlines = (UserProfileInline, )
    
    # 1. Añade 'get_organization' a la lista principal
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'get_organization')
    
    # 2. Permite buscar en los datos del perfil y la organización
    # Usamos 'userprofile' (el nombre por defecto de la relación)
    search_fields = ('username', 'email', 'userprofile__rut', 'userprofile__organization__name')
    
    # 3. Función para obtener la organización (necesaria para list_display)
    def get_organization(self, instance):
        # Usamos .userprofile (la corrección del error)
        # Esto hace la consulta a la relación inversa
        return instance.userprofile.organization.name
    get_organization.short_description = 'Organización'
    
    # 4. Optimización (evita que Django haga una consulta a la BD por cada usuario listado)
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        # Usamos 'userprofile' en select_related para evitar el error FieldError
        return queryset.select_related('userprofile', 'userprofile__organization')


# C. Desregistrar y Re-registrar
# 5. Desregistra el modelo User original (el nativo de Django)
admin.site.unregister(User)
# 6. Registra nuestra versión Customizada (con el Perfil incrustado)
admin.site.register(User, CustomUserAdmin)

# 7. Registrar los modelos simples (este código ya lo tenías)
admin.site.register(Organization)
admin.site.register(Module)