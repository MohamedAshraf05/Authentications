from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'role', 'date_joined', 'is_active', 'is_staff']



class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        
        data["user"] = {
            'id' : self.user.id,
            "email" : self.user.email,
            "role" : self.user.role,
            "username" : self.user.username         
        }

        return data
    
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True , min_length=8)
    class Meta:
        model = User
        fields = ['email' , 'username' , 'password' , 'role']

    def create(self , validated_data):
        password = validated_data.pop('password')   
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user 
    