from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.decorators import login_required, permission_required 
from django.db.models import Q
from django.http import HttpResponseRedirect, HttpResponse


from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from .models import Product, Category, AlertConfig
from .forms import ProductForm, CategoryForm, AlertConfigForm 

"""
@login_required
def cliente_index(request):
    context = {'dashboard_title': 'Panel de Control'}
    return render(request, 'cliente/index.html', context)
"""
@login_required
def index(request):
    return render(request, 'catalogo/index.html', {})




class CategoryListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Category
    template_name = 'catalogo/category_list.html'
    context_object_name = 'categories'
    permission_required = 'catalogo.view_category' 
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(name__icontains=search_query)
        return queryset.order_by('name')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query_string'] = self.request.GET.urlencode()
        return context

class CategoryCreateView(PermissionRequiredMixin, LoginRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'catalogo/category_form.html'
    success_url = reverse_lazy('catalogo:category_list_html')
    permission_required = 'catalogo.add_category'

class CategoryUpdateView(PermissionRequiredMixin, LoginRequiredMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'catalogo/category_form.html'
    success_url = reverse_lazy('catalogo:category_list_html')
    permission_required = 'catalogo.change_category'

class CategoryDeleteView(PermissionRequiredMixin, LoginRequiredMixin, DeleteView):
    model = Category
    template_name = 'catalogo/category_confirm_delete.html'
    success_url = reverse_lazy('catalogo:category_list_html')
    permission_required = 'catalogo.delete_category'



class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Product
    template_name = 'catalogo/product_list.html'
    context_object_name = 'products'
    paginate_by = 10 
    permission_required = 'catalogo.view_product' 

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) | 
                Q(description__icontains=search_query) |
                Q(category__name__icontains=search_query) # Búsqueda por categoría
            ).distinct() # Evitar duplicados por la relación ManyToMany
        return queryset.order_by('name')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query_string'] = self.request.GET.urlencode()
        return context


class ProductCreateView(PermissionRequiredMixin, LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalogo/product_form.html'
    success_url = reverse_lazy('catalogo:product_list_html')
    permission_required = 'catalogo.add_product'

class ProductUpdateView(PermissionRequiredMixin, LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalogo/product_form.html'
    success_url = reverse_lazy('catalogo:product_list_html')
    permission_required = 'catalogo.change_product'

class ProductDeleteView(PermissionRequiredMixin, LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'catalogo/product_confirm_delete.html'
    success_url = reverse_lazy('catalogo:product_list_html')
    permission_required = 'catalogo.delete_product'



class AlertConfigUpdateView(PermissionRequiredMixin, LoginRequiredMixin, UpdateView):
    model = AlertConfig
    form_class = AlertConfigForm
    template_name = 'catalogo/alert_config_form.html'
    permission_required = 'catalogo.change_alertconfig'
    context_object_name = 'alert_config' 
    
    def get_success_url(self):
        # Redirigir de vuelta a la lista de productos
        return reverse_lazy('catalogo:product_list_html')

    def get_object(self, queryset=None):
        product_pk = self.kwargs.get(self.pk_url_kwarg)
        try:
            # Si existe AlertConfig, la devolvemos
            return AlertConfig.objects.get(product__pk=product_pk)
        except AlertConfig.DoesNotExist:
            # Si NO existe, creamos una instancia SÓLO en memoria
            product = get_object_or_404(Product, pk=product_pk)
            return AlertConfig(product=product)

    def form_valid(self, form):
        product_pk = self.kwargs.get(self.pk_url_kwarg)
        product = get_object_or_404(Product, pk=product_pk)
        
        # Usamos update_or_create para manejar tanto la creación como la actualización
        AlertConfig.objects.update_or_create(
            product=product,
            defaults={
                'minimo': form.cleaned_data['minimo'],
                'maximo': form.cleaned_data['maximo'],
                'excesivo': form.cleaned_data['excesivo'],
            }
        )
        # Redirigimos manualmente
        return HttpResponseRedirect(self.get_success_url())
    

@login_required
@permission_required('catalogo.view_product') # estas van asi porque son endpoin y el permission_required no maneja controles para peticiones 
def export_products_excel(request):
    
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="productos.xlsx"'
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Productos"


@login_required
@permission_required('catalogo.view_category') # carga html = permission_require; funciona como punto medio = permission_required
def export_categories_excel(request):
        
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="categorias.xlsx"'
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Categorias"