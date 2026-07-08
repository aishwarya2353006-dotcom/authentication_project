from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import RegisterSerializer


# Register API
@api_view(["POST"])
def register(request):

    username = request.data.get("username")

    if User.objects.filter(username=username).exists():
        return Response(
            {"message": "Username already exists"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Registration Successful"},
            status=status.HTTP_201_CREATED,
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Login API
@api_view(["POST"])
def login_user(request):

    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(
        request,
        username=username,
        password=password,
    )

    if user is not None:
        login(request, user)

        return Response(
            {
                "message": "Login Successful",
                "username": user.username,
            },
            status=status.HTTP_200_OK,
        )

    return Response(
        {"message": "Invalid Username or Password"},
        status=status.HTTP_401_UNAUTHORIZED,
    )


# Dashboard API
@api_view(["GET"])
def dashboard(request):

    if not request.user.is_authenticated:
        return Response(
            {"message": "Unauthorized"},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    return Response(
        {
            "message": "Welcome to Dashboard",
            "username": request.user.username,
        }
    )


# Logout API
@api_view(["POST"])
def logout_user(request):

    logout(request)

    return Response(
        {"message": "Logout Successful"},
        status=status.HTTP_200_OK,
    )