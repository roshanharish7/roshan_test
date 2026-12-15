from rest_framework import serializers

from django.contrib.auth.models import User

from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:

        model = Employee

        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ['username', 'email', 'password']

        extra_kwargs = {

            'password': {'write_only': True}

        }

    def create(self, validated_data):

        return User.objects.create_user(**validated_data)

    