from django.contrib import admin
from .models import Category, Product, AlertConfig

class AlertConfigInline(admin.StackedInline):
    model = AlertConfig
    can_delete = True 

class ProductAdmin(admin.ModelAdmin):
    inlines = [AlertConfigInline]
    list_display = ('name', 'is_active', 'get_categories')
    
    def get_categories(self, obj):
        return ", ".join([c.name for c in obj.category.all()])
    get_categories.short_description = 'Categorías'

admin.site.register(Category)
admin.site.register(Product, ProductAdmin) 
