from django.db import models
from accounts.models import Organization 

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ManyToManyField(Category,blank=True,)
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class AlertConfig(models.Model):
    product = models.OneToOneField(Product,on_delete=models.CASCADE)

    minimo = models.DecimalField(max_digits=10, decimal_places=2, help_text="Valor mínimo aceptable.")
    maximo = models.DecimalField(max_digits=10, decimal_places=2, help_text="Valor máximo aceptable.")
    excesivo = models.DecimalField(max_digits=10, decimal_places=2, help_text="Valor que dispara una alerta crítica.")
    
    def __str__(self):
        return f"Alerta para {self.product.name}"