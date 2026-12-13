from django.urls import path,include
from .views import *
urlpatterns = [
    path('add_profile/',add_profile,name='add_profile'),
    path('profile/',profile,name='profile'),
    path('add_transaction/',add_tranzaction,name='add_transaction'),
    path('see_tranzaction/',see_tranzaction, name='see_tranzaction'),
    path('sees_tranzaction/',see_by_id_tranzaction, name='see_by_id_tranzaction'),
    path('delete_tranzaction/',delete_tranzaction, name='delete_tranzaction'),

]
