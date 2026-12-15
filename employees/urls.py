from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .views import EmployeeListCreate, EmployeeDetail, UserRegistration


urlpatterns = [

    path('employees/', EmployeeListCreate.as_view()),

    path('employees/<int:pk>/', EmployeeDetail.as_view()),

    path('register/', UserRegistration.as_view()),

    path('login/', obtain_auth_token),

]