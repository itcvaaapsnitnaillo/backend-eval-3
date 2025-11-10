from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import index, ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView,AlertConfigUpdateView,CategoryListView, CategoryCreateView, CategoryUpdateView, CategoryDeleteView

app_name = 'catalogo'

#router = DefaultRouter()
#router.register(r'categorias', CategoryViewSet, basename='categoria')
#router.register(r'productos', ProductViewSet, basename='producto')


urlpatterns = [
    #path('', include(router.urls)),
    path('', index, name='index'),

    path('products/list/', ProductListView.as_view(), name='product_list_html'),
    path('products/new/', ProductCreateView.as_view(), name='product_create_html'),
    path('products/edit/<int:pk>/', ProductUpdateView.as_view(), name='product_update_html'),
    path('products/delete/<int:pk>/', ProductDeleteView.as_view(), name='product_delete_html'),
    
    path('categories/list/', CategoryListView.as_view(), name='category_list_html'),
    path('categories/new/', CategoryCreateView.as_view(), name='category_create_html'),
    path('categories/edit/<int:pk>/', CategoryUpdateView.as_view(), name='category_update_html'),
    path('categories/delete/<int:pk>/', CategoryDeleteView.as_view(), name='category_delete_html'),
    
    path('alerts/edit/<int:pk>/', AlertConfigUpdateView.as_view(), name='alert_config_update_html'),
]