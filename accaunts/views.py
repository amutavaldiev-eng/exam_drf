from django.shortcuts import render,redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required


@api_view(['POST'])
def register(request):
    username = request.data.get("username")
    password = request.data.get("password")
    password2 = request.data.get("password2")
    if not username or not password or not password2:
        return Response({"error":"complate all"},status=status.HTTP_400_BAD_REQUEST)
    if password2 != password2:
        return Response({"error":"Both passwords not match"},status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.filter(username=username).exists()
    if user:
        return Response({"error":"This username is token"},status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username,password=password)
    return Response({"message":"Account created"},status=status.HTTP_201_CREATED)









@api_view(["POST"])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")
    if not username or not password:
        return Response({"error":"complate all"},status=status.HTTP_400_BAD_REQUEST)
    user = authenticate(request, username=username,password=password)
    if not user:
        return Response({"error":"Username or password incorrect"},status=status.HTTP_400_BAD_REQUEST)
    login(request,user)
    return Response({"message":"login succses"},status=status.HTTP_200_OK)



@api_view(["GET"])
@login_required
def logout_user(request):
    logout(request)
    return Response({"message":"Logout succsess"},status=status.HTTP_200_OK)





@api_view(["POST"])
@login_required
def change_password(request):
    old_password = request.data.get("old_password")
    new_password = request.data.get("new_password")
    user = request.user
    if not old_password or not new_password :
        return Response({"error":"complate all"},status=status.HTTP_400_BAD_REQUEST)
    if not user.check_password(old_password):
        return Response({"error":"old password is incorrect"},status=status.HTTP_400_BAD_REQUEST)
    user.set_password(new_password)
    user.save()
    return Response({"message":"Password changed success"},status=status.HTTP_200_OK)