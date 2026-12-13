from django.shortcuts import render,redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .serializer import * 
from django.core.paginator import Paginator
from .models import *


@api_view(["GET"])
@login_required
def profile(request):
    profile = Profile.objects.get(user=request.user)
    serializer = ProfileSerilizer(profile)
    return Response(serializer.data,status=status.HTTP_200_OK)



@api_view(["POST"])
@login_required
def add_profile(request):
    serializer = ProfileSerilizer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



@api_view(["POST"])
@login_required
def add_tranzaction(request):
    serializer = TarnzactionSerilaizer(data=request.data)
    if serializer.is_valid():
        profile = Profile.objects.get(user=request.user)
        if request.data['type'] == 'expense':
            if profile.balance < request.data['amount']:
                return Response({"error": "Many is not much"},status=status.HTTP_400_BAD_REQUEST)
            profile.balance -= request.data['amount']
        elif request.data['type'] == 'income':
            profile.balance += request.data['amount']
        profile.save()
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(["GET"])
@login_required
def see_tranzaction(request):
    tranzactions = Tranzaction.objects.filter(user=request.user)
    serializer = TarnzactionSerilaizer(tranzactions,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)



@api_view(["GET"])
@login_required
def see_by_id_tranzaction(request,pk):
    tranzaction = Tranzaction.objects.get(id=pk)
    serializer = TarnzactionSerilaizer(tranzaction)
    return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(["DELETE"])
@login_required 
def delete_tranzaction(request,pk):
    tranzaction = Tranzaction.objects.get(id=pk)
    tranzaction.delete()
    return Response({"message":"Tranzaction deleted"},status=status.HTTP_200_OK)