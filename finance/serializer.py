from rest_framework.serializers import ModelSerializer, Serializer
from .models import *

class TarnzactionSerilaizer(ModelSerializer):
    class Meta:
        models = Tranzaction
        fields = '__all__'
        read_only_fields = ["created_at",'user']
        
class ProfileSerilizer(ModelSerializer):
    class Meta:
        models = Profile
        fields = '__all__'
        read_only_fields = ["created_at",'status','balance']
        