from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token

from .models import Employee
from .serializers import EmployeeSerializer, UserSerializer


# List and Create Employees

class EmployeeListCreate(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


# Retrieve, Update and Delete Employees

class EmployeeDetail(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            employee = Employee.objects.get(id=pk)
            serializer = EmployeeSerializer(employee)
            return Response(serializer.data)

        except Employee.DoesNotExist:
            return Response({"message": "Employee not found"}, status=404)

    def put(self, request, pk):
        try:
            employee = Employee.objects.get(id=pk)
            serializer = EmployeeSerializer(employee, data=request.data)

            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)

            return Response(serializer.errors, status=400)

        except Employee.DoesNotExist:
            return Response({"message": "Employee not found"}, status=404)

    def delete(self, request, pk):
        try:
            employee = Employee.objects.get(id=pk)
            employee.delete()
            return Response(status=204)

        except Employee.DoesNotExist:
            return Response({"message": "Employee not found"}, status=404)


# User Registration API

class UserRegistration(APIView):

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            token = Token.objects.create(user=user)

            return Response({
                'message': 'Registration successful',
                'token': token.key
            }, status=201)

        return Response(serializer.errors, status=400)