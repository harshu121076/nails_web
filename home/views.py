from urllib import request
from django.shortcuts import redirect, render


from .models import*
from django.contrib.auth.models import User
from django.contrib.auth.hashers import check_password
from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
# Create your views here.

     

  
def login(request):
    if request.session.get("name"):
         return redirect("/manage/dashbord/")
    if request.method=="POST":
         Username=request.POST.get("Username")
         Password=request.POST.get("Password")
         userinfo=AdminUserMaster.objects.filter(Adm_Email=Username,Adm_Possword=Password).first() 
          
         if userinfo:
           request.session["name"]=userinfo.Adm_Name
           request.session["email"]=userinfo.Adm_Email
           return redirect('/manage/dashbord/')
         else:
           errorMessage ="Invalid Credentials."
           return render(request,'login.html',{"message":errorMessage})
    return render(request,'login.html')

def category(request):
    if request.method=="POST":
        data =request.POST
        CtmName=data.get('CtmName')
        CtmSeqno=data.get('CtmSeqno')

        CtmSlug =CtmName
        CtmStatum=True

        print( CtmName)
        print( CtmSeqno)
        print( CtmSlug)
        print( CtmStatum)

        Categorymaster.objects.create(
           CtmName=CtmName,
           CtmSeqno=CtmSeqno,
           CtmSlug=CtmSlug,
           CtmStatum=CtmStatum
       )


      
    queryest=Categorymaster.objects.all()
    return render(request,"addmin.html",{"queryest":queryest})

    
def dashbord_view(request):
     if request.session.get('email'):
        return render(request,'dashbord.html')
     else:
         return render(request,'/manage/login/')


def aartcal_view(request):
     return render(request,'aartical.html')

 
def add_view(request):
     return render(request,'aart.html')


def Category_view(request):# category table
      queryest =Categorymaster.objects.all()
      print(queryest)
      return render(request,'Category.html',{"queryest":queryest})

def artlist(request):
    art = Article_Master.objects.all()
    print('art')
    return render(request,"aartical.html",{'art':art})

def data_view(request): # category form
     print("add")
     if request.method=="POST":
        print("post data")
        data =request.POST
        CtmName=data.get('CtmName')
        CtmSeqno=data.get('CtmSeqno')
        CtmSlug =CtmName
        CtmStatum=True

        print(CtmName)
        print(CtmSeqno)
        print(CtmSlug)
        print(CtmStatum)

        Categorymaster.objects.create(
           CtmName=CtmName,
           CtmSeqno=CtmSeqno,
           CtmSlug=CtmSlug,
           CtmStatum=CtmStatum
       )


      
        return redirect('/manage/Category_view/')
     return render(request,"addmin.html")


def artCreate(request):
    print("demo")
    if request.method =="POST":
        artCat =request.POST.get('artCat')
        artTitle =request.POST.get('artTitle')
        artDesc =request.POST.get('artDesc')
        artStatus  =True
        artImg =request.FILES.get('artImg')

        a= Categorymaster.objects.filter(id=artCat).first()
        arts =Article_Master.objects.create(
            artCat=a,
            artTitle=artTitle,
            artDesc=artDesc,
            artStatus=artStatus,
            artImg=artImg,
             
        )
        arts.save()
        return redirect('/manage/articles/')
    art= Categorymaster.objects.all()
    records = Categorymaster.objects.all()
    return render(request,'aart.html',{"art":art,"records":records})

def signout(request):
    request.session.flush() 
    return redirect('/manage/login/')

def delete_deta(request,id):
    print("delet")
    queryeset=Categorymaster.objects.get(id=id)
    queryeset.delete()
    return redirect('/manage/Category_view/')

def artdelete(request,id):
    print('dlelete data')
    data=Article_Master.objects.get(id=id)
    if data:
        data.delete()
        return redirect('/manage/articles/')


def catEdit(request,id):
    catData=Categorymaster. objects.get(id=id)

    if request.method =="POST":
        print("catEdit")
        name=request.POST.get("name")
        cId=request.POST.get("id")
        seqno=request.POST.get("seqno")

        slug =name.lower().replace(" ","-")
        status=True
        if request.POST.get("status") == None:
            status=False
        isSeqNo =Categorymaster.objects.filter(CtmSeqno=seqno).first()
        
        if isSeqNo:
            id1 = str (isSeqNo.id)
            id2 = str (cId)
            if id1==id2:
                print("id MAtch")
                catData.CtmName=name
                catData.CtmSlug=slug
                catData.CtmSeqno=seqno
                catData.CtmStatum=status
                catData.save()
                return redirect('/manage/Category_view/')
            else:
                print("id does not match")
                errorMsg ="seq no is already exist."
                return render(request,"catedit.html",   {"errorMsg":errorMsg,"data":catData})
        else:
            print("edit")
            print("name =",catData.id)    
            catData.CtmName=name
            catData.CtmSlug=slug
            catData.CtmSeqno=seqno
            catData.CtmStatum=status
            catData.save()

            return redirect('/manage/Category_view')

    return render(request,"catedit.html",{"data":catData})   

def artEdit(request, id):
    artData = Article_Master.objects.get(id=id)

    if request.method == "POST":
        Cat = request.POST.get("Cat")
        Title = request.POST.get("artTitle")
        Desc = request.POST.get("artDesc")
        status = request.POST.get("status")
        
        print("category = ",Cat)
        if 'artImg' in request.FILES:
            artImg = request.FILES['artImg']
            artData.artImg = artImg 


       
       
        if request.POST.get("status")==None:
            status = True
        Cat = Categorymaster.objects.filter(id=Cat).first()
        artData.artCat_id = Cat.id
        artData.artTitle = Title  
        artData.artDesc = Desc
        artData.artStatus = status
        artData.save()


        

       

        return redirect('/manage/articles/')
    records = Categorymaster.objects.all()
    return render(request, "artedit.html", {"data": artData,"records":records})




