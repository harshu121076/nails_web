from django.shortcuts import redirect, render

from myapp.models import *

# Create your views here.
def app(request):
     if request.session.get('name'):
          return redirect("/about/")
     if request.method =="POST":
         Username = request.POST.get("Username")
         Password = request.POST.get("Password")
         userinfo=AdminUserMaster.objects.filter(admEmail=Username,admPassword=Password).first()

         if userinfo:
          request.session["name"]=userinfo.admName
          request.session["email"]=userinfo.admEmail
          return redirect('/about/')
         else:
             errorMessage ="Invalid Credentials."
         return render(request,'app.html',{"message":errorMessage})
     return render(request,'app.html')
   

     

def about(request):
     if  request.session.get('name'):
          return render(request,'about.html',)
     else:
         return redirect('/app/')
     
def logout(request):
    request.session.flush()
    return redirect('/app/')