from .views import *
from django.urls import path,include

urlpatterns = [
    
    path('register/',register,name='register'),
    path('login/',login_user,name='register'),
    path('logout/',logout_user,name='logout'),
    path('change_password/',change_password,name='change_password'),
]
