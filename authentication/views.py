from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import UserRegistrationSerializer, UserLoginSerializer


@api_view(["POST"])
@permission_classes([AllowAny])
def register_user(request):
	serializer = UserRegistrationSerializer(data=request.data)
	if not serializer.is_valid():
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

	user: User = serializer.save()
	refresh = RefreshToken.for_user(user)
	return Response(
		{
			"message": "User registered successfully",
			"user": {
				"id": user.id,
				"username": user.username,
				"email": user.email,
				"first_name": user.first_name,
				"last_name": user.last_name,
			},
			"tokens": {"refresh": str(refresh), "access": str(refresh.access_token)},
		},
		status=status.HTTP_201_CREATED,
	)


@api_view(["POST"])
@permission_classes([AllowAny])
def login_user(request):
	serializer = UserLoginSerializer(data=request.data)
	if not serializer.is_valid():
		return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

	username = serializer.validated_data["username"]
	password = serializer.validated_data["password"]
	user = authenticate(request, username=username, password=password)
	if user is None:
		return Response({"detail": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)

	refresh = RefreshToken.for_user(user)
	return Response(
		{
			"message": "Login successful",
			"user": {
				"id": user.id,
				"username": user.username,
				"email": user.email,
				"first_name": user.first_name,
				"last_name": user.last_name,
			},
			"tokens": {"refresh": str(refresh), "access": str(refresh.access_token)},
		},
		status=status.HTTP_200_OK,
	)

