from django.db import models
from django.conf import settings
from django.contrib.auth.models import Group 


class Organization(models.Model):
    name = models.CharField(max_length=150, unique=True)
    
    def __str__(self):
        return self.name

class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, )
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, )
    rut = models.CharField(max_length=12, unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return f"Perfil de {self.user.username} ({self.organization.name})"

class Module(models.Model):
    """Representa un módulo de la aplicación para gestionar permisos (Roles)."""
    # Identificador único para usar en código (ej: 'ventas')
    slug = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
