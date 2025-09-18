from rest_framework import serializers
from .models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    fecha_creacion = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    fecha_ultima_modificacion = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    
    class Meta:
        model = Producto
        fields = '__all__'