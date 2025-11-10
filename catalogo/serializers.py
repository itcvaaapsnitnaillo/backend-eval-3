from rest_framework import serializers
from .models import Category, Product, AlertConfig


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class AlertConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = AlertConfig
        exclude = ['product'] 
  
class ProductSerializer(serializers.ModelSerializer):
    alert_config = AlertConfigSerializer(source='alertconfig', read_only=True)
    category_names = serializers.SerializerMethodField() 

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'is_active', 'category', 'category_names', 'alert_config']
        read_only_fields = ['category_names', 'alert_config']
        
    def get_category_names(self, obj):
        return [c.name for c in obj.category.all()]