from rest_framework import serializers 
from myapp.models import * 

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product 
        fields='__all__'
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields='__all__' 
    def to_representation(self, instance):
        resp = super().to_representation(instance)
        resp['product'] = ProductSerializer(instance.product).data    
        return resp 
    
    def validate_quan(self,value):
        if value >= 3:
            raise serializers.ValidationError("Quantity must be less than 3.")
        return value 