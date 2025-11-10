from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ZoneViewSet, ReadingViewSet, ZoneListView, ZoneCreateView, ZoneUpdateView, ZoneDeleteView
from .views import DeviceViewSet, DeviceListView, DeviceCreateView, DeviceUpdateView, DeviceDeleteView
from .views import cliente_index, export_zones_excel, export_devices_excel

app_name = 'cliente'


router = DefaultRouter()
router.register(r'zonas', ZoneViewSet, basename='zona')
router.register(r'dispositivos', DeviceViewSet, basename='dispositivo')
router.register(r'lecturas', ReadingViewSet, basename='lectura')

urlpatterns = [
    #path('', include(router.urls)),
    path('', cliente_index, name='index'),
    path('api/', include(router.urls)),
    path('zonas/export/excel/', export_zones_excel, name='zone_export_excel'),
    path('zonas/list/', ZoneListView.as_view(), name='zone_list_html'),
    path('zonas/new/', ZoneCreateView.as_view(), name='zone_create_html'),
    path('zonas/edit/<int:pk>/', ZoneUpdateView.as_view(), name='zone_update_html'),
    path('zonas/delete/<int:pk>/', ZoneDeleteView.as_view(), name='zone_delete_html'),
    
    path('devices/export/excel/', export_devices_excel, name='device_export_excel'), 
    path('devices/list/', DeviceListView.as_view(), name='device_list_html'),
    path('devices/new/', DeviceCreateView.as_view(), name='device_create_html'),
    path('devices/edit/<int:pk>/', DeviceUpdateView.as_view(), name='device_update_html'),
    path('devices/delete/<int:pk>/', DeviceDeleteView.as_view(), name='device_delete_html'),

]