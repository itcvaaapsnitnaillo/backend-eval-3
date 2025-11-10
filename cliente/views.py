import openpyxl

from rest_framework import viewsets, status, serializers
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin, PermissionRequiredMixin
from django.contrib.auth.decorators import login_required
from django.db.models import F # Importar F para acceder a campos de relacionados

from .forms import ZoneForm, DeviceForm

from .models import Zone, Device, Reading
from .serializers import ZoneSerializer, DeviceSerializer, ReadingSerializer
from accounts.permissions import IsOwnerOrganization, IsAdminOrReadOnly, IsEditorOrReadOnly 


from catalogo.models import AlertConfig 


@login_required
def cliente_index(request):
    context = {'dashboard_title': 'Panel de Control'}
    return render(request, 'cliente/index.html', context)

def zone_list_html(request):
    context = {'page_title': 'Mantenedor de Zonas'}
    return render(request, 'cliente/zone_list.html', context)

"""
class ZoneViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwnerOrganization]
    serializer_class = ZoneSerializer
    
    def get_queryset(self):
        user_organization = self.request.user.userprofile.organization
        return Zone.objects.filter(organization=user_organization)
    
    def perform_create(self, serializer):
        user_organization = self.request.user.userprofile.organization
        serializer.save(organization=user_organization)
"""

class ZoneViewSet(viewsets.ModelViewSet):
    #   - IsAuthenticated: Debe estar logueado.
    #   - IsOwnerOrganization: Solo datos de su organización.
    #   - IsEditorOrReadOnly: Restringe la escritura a Editores/Administradores.
    permission_classes = [IsAuthenticated, IsOwnerOrganization, IsEditorOrReadOnly]
    serializer_class = ZoneSerializer
    
    def get_queryset(self):
        user_organization = self.request.user.userprofile.organization
        return Zone.objects.filter(organization=user_organization)
    
    def perform_create(self, serializer):
        user_organization = self.request.user.userprofile.organization
        serializer.save(organization=user_organization)

"""
class DeviceViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwnerOrganization]
    serializer_class = DeviceSerializer
    
    def get_queryset(self):
        user_organization = self.request.user.userprofile.organization
        return Device.objects.filter(organization=user_organization)
        
    def perform_create(self, serializer):
        user_organization = self.request.user.userprofile.organization
        serializer.save(organization=user_organization)

"""

class ZoneOwnerMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.userprofile.organization == self.get_object().organization
        
class ZoneListView(LoginRequiredMixin, ListView):
    model = Zone
    template_name = 'cliente/zone_list.html'
    context_object_name = 'zones'

    pagination_options = [5, 15, 30, 50]

def get_queryset(self):
        user_organization = self.request.user.userprofile.organization
        return Zone.objects.filter(organization=user_organization).order_by('name')
        order_by = self.request.GET.get('order_by', 'name')
        if order_by in ['name', 'address']:
                queryset = queryset.order_by(order_by)
        
        search_query = self.request.GET.get('q')
        if search_query:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(name__icontains=search_query) | Q(address__icontains=search_query)
            )

        return queryset
def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        page_size_from_url = self.request.GET.get('page_size')
        if page_size_from_url and int(page_size_from_url) in self.pagination_options:
             page_size = int(page_size_from_url)
             self.request.session['page_size'] = page_size
        else:
             # Si no está en URL, intenta obtenerlo de la sesión, sino usa 15
             page_size = self.request.session.get('page_size', 15)
             
        # Convertir a entero y asegurar que sea una opción válida
        page_size = int(page_size)
        if page_size not in self.pagination_options:
             page_size = 15 # Valor seguro por defecto

        # Aplicar Paginación
        paginator = Paginator(self.get_queryset(), page_size)
        page = self.request.GET.get('page')
        
        # Obtener la página actual
        page_obj = paginator.get_page(page)

        # Actualizar el contexto
        context['page_obj'] = page_obj
        context['zones'] = page_obj.object_list
        context['pagination_options'] = self.pagination_options
        context['current_page_size'] = page_size
        
        # 2. 🛑 LÓGICA DE BUSCADOR/ORDENAMIENTO (para mantener el estado)
        # Esto asegura que los enlaces del paginador/ordenamiento mantengan la búsqueda
        context['query_string'] = self.request.GET.urlencode()
        
        return context

"""
class ZoneCreateView(LoginRequiredMixin, CreateView):
    model = Zone
    form_class = ZoneForm
    template_name = 'cliente/zone_form.html'
    success_url = reverse_lazy('cliente:zone_list_html')
    def form_valid(self, form):
        form.instance.organization = self.request.user.userprofile.organization
        return super().form_valid(form)
"""
# class ZoneCreateView(PermissionRequiredMixin, LoginRequiredMixin, CreateView):
class ZoneCreateView( LoginRequiredMixin, CreateView):

    model = Zone
    form_class = ZoneForm
    template_name = 'cliente/zone_form.html'
    success_url = reverse_lazy('cliente:zone_list_html')

    permission_required = 'cliente.add_zone' # ni idea del proceso pero la clase padre PermissionRequiredMixin la usa para los permisos. tal parese los permisos anteriores solo funcionan en las apis pero este igual hace que solo puedan crear o en el caso de "ZoneDeleteView" borrar em su propia organisacion 

    def form_valid(self, form):
        form.instance.organization = self.request.user.userprofile.organization
        return super().form_valid(form)
    
class ZoneUpdateView(ZoneOwnerMixin, UpdateView):
    model = Zone
    form_class = ZoneForm
    template_name = 'cliente/zone_form.html'
    success_url = reverse_lazy('cliente:zone_list_html')

class ZoneDeleteView(PermissionRequiredMixin, ZoneOwnerMixin, DeleteView):
    model = Zone
    template_name = 'cliente/zone_confirm_delete.html'
    success_url = reverse_lazy('cliente:zone_list_html')

    permission_required = 'cliente.delete_zone'


class DeviceOwnerMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.userprofile.organization == self.get_object().organization



class DeviceViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwnerOrganization, IsAdminOrReadOnly]
    serializer_class = DeviceSerializer
    
    def get_queryset(self):
        user_organization = self.request.user.userprofile.organization
        return Device.objects.filter(organization=user_organization)
        
    def perform_create(self, serializer):
        user_organization = self.request.user.userprofile.organization
        serializer.save(organization=user_organization)


    
class DeviceListView(LoginRequiredMixin, ListView):
    model = Device
    template_name = 'cliente/device_list.html'
    context_object_name = 'devices' #con este lo llamas en el html

    pagination_options = [5, 15, 30, 50]

    def get_queryset(self):
        user_organization = self.request.user.userprofile.organization
        queryset = Device.objects.filter(organization=user_organization).select_related('zone').order_by('serial_number')
        
        # Lógica de Ordenamiento
        order_by = self.request.GET.get('order_by', 'serial_number')
        if order_by in ['serial_number', 'product', 'zone__name']: # Puedes ordenar por el nombre de la zona usando __
            queryset = queryset.order_by(order_by)
        
        # Lógica de Buscador
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(serial_number__icontains=search_query) | 
                Q(product__name__icontains=search_query) | 
                Q(zone__name__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        page_size_from_url = self.request.GET.get('page_size')
        if page_size_from_url and int(page_size_from_url) in self.pagination_options:
            page_size = int(page_size_from_url)
            self.request.session['page_size'] = page_size
        else:
            page_size = self.request.session.get('page_size', 15)
             
        page_size = int(page_size)
        if page_size not in self.pagination_options:
            page_size = 15

        paginator = Paginator(self.get_queryset(), page_size)
        page = self.request.GET.get('page')
        page_obj = paginator.get_page(page)

        context['page_obj'] = page_obj
        context['devices'] = page_obj.object_list # ✅ IMPORTANTE: Usar 'devices'
        context['pagination_options'] = self.pagination_options
        context['current_page_size'] = page_size
        context['query_string'] = self.request.GET.urlencode()
        
        return context

class DeviceCreateView(PermissionRequiredMixin, LoginRequiredMixin, CreateView):
    model = Device
    form_class = DeviceForm
    template_name = 'cliente/device_form.html' # ✅ FALTABA template_name
    success_url = reverse_lazy('cliente:device_list_html')

    permission_required = 'cliente.add_device'

    def form_valid(self, form):
        form.instance.organization = self.request.user.userprofile.organization
        return super().form_valid(form)
    
class DeviceUpdateView(DeviceOwnerMixin, UpdateView):
    model = Device
    form_class = DeviceForm
    template_name = 'cliente/device_form.html'
    success_url = reverse_lazy('cliente:device_list_html')


     
class DeviceDeleteView(PermissionRequiredMixin,DeviceOwnerMixin, DeleteView):
    model = Device
    template_name = 'cliente/device_confirm_delete.html'
    success_url = reverse_lazy('cliente:device_list_html')

    permission_required = 'cliente.delete_device'



class ReadingViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated] 
    serializer_class = ReadingSerializer
    http_method_names = ['get', 'post', 'head', 'options'] # Limitar a GET y POST
    
    def get_queryset(self):
        user_organization = self.request.user.userprofile.organization
        return Reading.objects.filter(device__organization=user_organization)
    
    def perform_create(self, serializer):
        device = serializer.validated_data['device']
        value = serializer.validated_data['value']
        
        user_organization = self.request.user.userprofile.organization
        if device.organization != user_organization:
            raise serializers.ValidationError({"detail": "El dispositivo no pertenece a tu organización."})

        is_alert = False
        alert_type = None
        
        try:
            alert_config = AlertConfig.objects.get(product=device.product)
            
            if value < alert_config.minimo:
                is_alert = True
                alert_type = "MINIMO"
            elif value > alert_config.maximo:
                is_alert = True
                alert_type = "MAXIMO"
            elif value > alert_config.excesivo:
                is_alert = True
                alert_type = "EXCESIVO_CRITICO"

        except AlertConfig.DoesNotExist:
            pass 
        
        serializer.save(is_alert=is_alert, alert_type=alert_type)
        
        device.last_reading = serializer.instance.timestamp
        device.save()



@login_required
def export_zones_excel(request):
    user_organization = request.user.userprofile.organization
    queryset = Zone.objects.filter(organization=user_organization).order_by('name')
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',)
    response['Content-Disposition'] = f'attachment; filename=Zonas_{user_organization.name}.xlsx'

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Zonas"

    headers = ['ID', 'Nombre de Zona', 'Dirección', 'Organización']
    sheet.append(headers)

    for zone in queryset:
        row_data = [zone.id,zone.name,zone.address,zone.organization.name,]
        sheet.append(row_data)

    workbook.save(response)
    return response



@login_required
def export_devices_excel(request):
    user_organization = request.user.userprofile.organization
    # Usar select_related para obtener la Zona y el Producto en una sola consulta
    queryset = Device.objects.filter(organization=user_organization).select_related('zone', 'product').order_by('serial_number')
    
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = f'attachment; filename=Dispositivos_{user_organization.name}.xlsx'

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Dispositivos"

    headers = ['ID', 'N° de Serie', 'Producto', 'Zona', 'Activo', 'Última Lectura', 'Organización']
    sheet.append(headers)

    for device in queryset:
        row_data = [
            device.id,
            device.serial_number,
            device.product.name,
            device.zone.name, 
            "Sí" if device.is_active else "No",
            device.last_reading.strftime("%Y-%m-%d %H:%M:%S") if device.last_reading else 'N/A',
            device.organization.name,
        ]
        sheet.append(row_data)

    workbook.save(response)
    return response