from django.db import models
from accounts.models import Organization
from catalogo.models import Product 

class Zone(models.Model):
    organization = models.ForeignKey(Organization,on_delete=models.CASCADE,)
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.organization.name})"

class Device(models.Model):
    organization = models.ForeignKey(Organization,on_delete=models.CASCADE,)
    product = models.ForeignKey(Product,on_delete=models.PROTECT, )
    zone = models.ForeignKey(Zone,on_delete=models.PROTECT, ) 
    serial_number = models.CharField(max_length=100, unique=True) 
    is_active = models.BooleanField(default=True)
    last_reading = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"S/N: {self.serial_number} - {self.product.name}"
    




class Reading(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE,)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    timestamp = models.DateTimeField(auto_now_add=True) 
    is_alert = models.BooleanField(default=False) #alerta
    alert_type = models.CharField(max_length=50, blank=True, null=True) 

    def __str__(self):
        return f"Lectura de {self.device.serial_number} - Valor: {self.value}"
    
    class Meta:
        ordering = ['-timestamp']