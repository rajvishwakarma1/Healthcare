from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers


class UserRegistrationSerializer(serializers.ModelSerializer):
	password = serializers.CharField(write_only=True, trim_whitespace=False)

	class Meta:
		model = User
		fields = ("username", "email", "password", "first_name", "last_name")

	def validate_email(self, value: str) -> str:
		if value and User.objects.filter(email__iexact=value).exists():
			raise serializers.ValidationError("A user with this email already exists.")
		return value

	def validate_password(self, value: str) -> str:
		validate_password(value)
		return value

	def create(self, validated_data):
		password = validated_data.pop("password")
		user = User(**validated_data)
		user.set_password(password)
		user.save()
		return user


class UserLoginSerializer(serializers.Serializer):
	username = serializers.CharField()
	password = serializers.CharField(write_only=True, trim_whitespace=False)

	def validate(self, attrs):
		username = attrs.get("username")
		password = attrs.get("password")

		if not username or not password:
			raise serializers.ValidationError("Username and password are required.")

		return attrs

