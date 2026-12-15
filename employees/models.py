from django.db import models

# Create your models here.
from django.shortcuts import render

# Create your views here.

from django.db import models

class Employee(models.Model):

    name = models.CharField(max_length=100)

    employee_id = models.CharField(max_length=20, unique=True)

    department = models.CharField(max_length=100)

    designation = models.CharField(max_length=100)

    salary= models.FloatField()

    def __str__(self):
        
        return self.name