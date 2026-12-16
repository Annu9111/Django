from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from .forms import usersForm

def home(request):
    data = {
        'title':'Home page',
        'data':"welcome to this page",
        'alist':['annu','anu'],
        'number':[1,2,3,4,5,6],
    }
    return render(request,"index.html",data)

def submitForm(request):
    
    try:
        if request.method == "POST":
        # n1 = int(request.GET['num1'])
        # n2 = int(request.GET['num2'])
            n1 = int(request.POST.get('num1'))
            n2 = int(request.POST.get('num2'))
            ans = n1+n2
            
            data = {
                'n1':n1,
                'n2':n2,
                'ans':ans
            }
            return HttpResponseRedirect('/')
    except:
        pass
    return HttpResponse(request)


def about(request):
    return HttpResponse("welcome to my django project")

def courses(request):
    return HttpResponse("this is course function")

def course_details(request,course_id):
    return HttpResponse(course_id)

def user_form(request):
    ans = 0
    fn = usersForm()
    data = {"form":fn}
    try:
        if request.method == "POST":
        # n1 = int(request.GET['num1'])
        # n2 = int(request.GET['num2'])
            n1 = int(request.POST.get('num1'))
            n2 = int(request.POST.get('num2'))
            ans = n1+n2
            
            data = {
                'n1':n1,
                'n2':n2,
                'ans':ans,
                "form":fn,
            }
            return HttpResponseRedirect('/')
    except:
        pass
    return render(request,"userform.html",data)



