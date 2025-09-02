from django.shortcuts import render

from home.models import *
# Create your views here.


def oppr(request):
    return render(request, 'oppr.html')

def Home(request):
    return render(request, 'nails web.html')

def about(request):
    return render(request, 'aboutnail.html')

def silect(request):
    return render (request, 'gallry.html')

def Services(request):
    return render(request, 'Services.html')

def contact(request):
    return render(request,'contact.html')

def articale(request):
    return render(request,'artical.html')

def articlee(request):
     return render(request,'articlee.html')


def articlew(request):
     return render(request,'articlew.html')


def viweall(request):
    dynemic=Article_Master.objects.all()
    categorylist=Categorymaster.objects.all()
    return render(request,'viweall.html',{"dynemic":dynemic,"queryest":categorylist})

def product_views(request,id):
     dynemic = Article_Master.objects.filter(id=id).first()
     return render(request,'prodect.html',{'dynemic':dynemic})


