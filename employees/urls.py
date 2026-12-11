from django.urls import path
from . import views

urlpattern = [
    path('<int:id>/',views.employee_detail,name='employee_detail'),
    
    
]