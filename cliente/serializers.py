from rest_framework import serializers
from .models import Zone, Device, Reading

class ZoneSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(source='organization.name', read_only=True)

    class Meta:
        model = Zone
        fields = ['id', 'name', 'address', 'organization_name'] 
        read_only_fields = ['organization_name']


class DeviceSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(source='organization.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    zone_name = serializers.CharField(source='zone.name', read_only=True)


    class Meta:
        model = Device
        fields = ['id', 'serial_number', 'product', 'zone', 'is_active', 'last_reading','organization_name', 'product_name','zone_name',]
        read_only_fields = ['organization_name', 'product_name', 'zone_name']



# cliente/serializers.py (Agregar al final del archivo)

# ... (ZoneSerializer y DeviceSerializer anteriores)

# ----------------------------------------------------------------------
# 3. SERIALIZADOR DE READING (Lecturas)
# ----------------------------------------------------------------------
class ReadingSerializer(serializers.ModelSerializer):
    # Campos ReadOnly para output legible
    device_serial = serializers.CharField(source='device.serial_number', read_only=True)
    organization_name = serializers.CharField(source='device.organization.name', read_only=True)
    
    class Meta:
        model = Reading
        fields = [
            'id', 
            'device', 
            'value', 
            'timestamp', 
            'is_alert', 
            'alert_type', 
            'device_serial', 
            'organization_name'
        ]
        # Estos campos son solo output, el dispositivo y el valor son input.
        read_only_fields = ['timestamp', 'is_alert', 'alert_type', 'device_serial', 'organization_name']