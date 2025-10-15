from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status , permissions 
from rest_framework.response import Response
from rest_framework.generics import ListAPIView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken , TokenError
from .serializers import UserSerializer , CustomTokenObtainPairSerializer , RegisterSerializer
from .models import User
# Create your views here.


class RegistrationApiView(APIView):
    def post(self , request):
        serializer = RegisterSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status = status.HTTP_201_CREATED)
        return Response(serializer.errors , status = status.HTTP_400_BAD_REQUEST)
    
class CustomLoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class LogoutApiView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self , request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail" : "Logout successful"} , status = status.HTTP_205_RESET_CONTENT)
        except TokenError:
            return Response({"detail" : "Invalid token"} , status = status.HTTP_400_BAD_REQUEST)
        except KeyError:
            return Response({"detail" : "Refresh token is required"} , status = status.HTTP_400_BAD_REQUEST)


# class UserListApiView(ListAPIView):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer
#     permission_classes = [permissions.IsAuthenticated]

class UserListApiView(APIView):
    def get(self , request):
        user_id = request.user.id
        print(user_id)        
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"detail" : "User isn't exist in the database"})
        
        # Permissions or Authorizations
        if user.role not in ["DOCTOR" , "ADMIN"]:
            return Response({"detail" : "You do not have permission to perform this action"} , status = status.HTTP_403_FORBIDDEN)
        
        users = User.objects.all()
        serializer = UserSerializer(users , many=True)
        return Response(serializer.data , status = status.HTTP_200_OK)
    