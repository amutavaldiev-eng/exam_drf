from rest_framework.serializers import ModelSerializer
from .models import *

class TarnzactionSerilaizer(ModelSerializer):
    class Meta:
        model = Tranzaction
        fields = '__all__'
        read_only_fields = ['created_at', 'user']
        
        
class ProfileSerilizer(ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
        read_only_fields = ['created_at', 'status', 'balance']