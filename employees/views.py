from django.shortcuts import render,get_object_or_404
from .models import Employees

# Create your views here.
def employee_detail(request,id):
    employee = get_object_or_404(Employees,id = id)
    context = {
        
    }
    return render(request,'employee_detail.html')