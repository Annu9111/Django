from django.http import HttpResponse
from employees.models import Employees
from django.shortcuts import render


def home(request):
    employees = Employees.objects.all() 
    context = {
        'employees':employees
    }
    return render(request,'home.html',context)
 


