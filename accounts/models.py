from django.db import models
from django.contrib.auth.models import AbstractBaseUser , BaseUserManager , PermissionsMixin
# Create your models here.


# User manager

class UserManager(BaseUserManager):
    def create_user(self , email , password = None , **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email , **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user        

    def create_superuser(self , email , password = None , **extra_fields):
        extra_fields.setdefault('role' , "ADMIN")
        extra_fields.setdefault('is_staff' , True)
        extra_fields.setdefault('is_superuser' , True)
        return self.create_user(email , password , **extra_fields)



class User(AbstractBaseUser , PermissionsMixin):
    class Roles(models.TextChoices):
        ADMIN = "ADMIN" , "Admin"
        DOCTOR = "DOCTOR" , "Doctor"
        PATIENT = "Patient" , "patient"

    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=True)
    role = models.CharField(max_length=10 , choices=Roles.choices)
    date_joined = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email