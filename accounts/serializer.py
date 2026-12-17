from rest_framework import serializers
from .models import CustomUser


class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["correo","password","first_name","last_name","role"]

class LoginSerializer(serializers.Serializer):
    correo = serializers.EmailField(max_length= 255)
    password = serializers.CharField(max_length = 255)
    

class RefreshSerializer(serializers.Serializer):
    refresh_token = serializers.CharField(max_length = 255)
    
