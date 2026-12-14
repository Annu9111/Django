from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    data = {
        'title':'Home page',
        'data':"welcome to this page",
        'alist':['annu','anu'],
        'number':[1,2,3,4,5,6],
    }
    return render(request,"index.html",data)

def about(request):
    return HttpResponse("welcome to my django project")

def courses(request):
    return HttpResponse("this is course function")

def course_details(request,course_id):
    return HttpResponse(course_id)

