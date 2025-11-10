from django.contrib import admin
from .models import Zone, Device

class ZoneAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization', 'address')
    search_fields = ('name', 'organization__name')

class DeviceAdmin(admin.ModelAdmin):
    list_display = ('serial_number', 'product', 'zone', 'organization', 'is_active')
    search_fields = ('serial_number', 'organization__name')
    list_filter = ('is_active', 'zone')


admin.site.register(Zone, ZoneAdmin)
admin.site.register(Device, DeviceAdmin)