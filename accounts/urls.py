from django.urls import path
from .views import RegistrationApiView , CustomLoginView , LogoutApiView , UserListApiView
from rest_framework_simplejwt.views import TokenRefreshView


urlpatterns = [
    path('register/' , RegistrationApiView.as_view() , name='register'),
    path('login/' , CustomLoginView.as_view() , name='login'),
    path("login/refresh/" , TokenRefreshView.as_view() , name="refresh"),
    path('logout/' , LogoutApiView.as_view() , name='logout'),
    path('users/' , UserListApiView.as_view() , name='user-list'),
]