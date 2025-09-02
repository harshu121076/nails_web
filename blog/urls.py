"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
import operator
from django.contrib import admin
from django.urls import path
from blog import settings
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from home.views import*
from myapp.views import*
from web.views import *



urlpatterns = [
    path('home/', admin.site.urls),
    path('manage/login/',login, name="login"),
    path('manage/dashbord/', dashbord_view, name="dashbord_view"),
    path('manage/aartcal_view/', aartcal_view, name="aartcal_view"),
    path('manage/Category_view/', Category_view, name="Category_view"),
    path('manage/add_view/', add_view, name="add_view"),
    path('manage/data_view/', data_view, name="data_view"),
    path('app/',app,name='app'),
    path('about/',about,name='about'),
    path('logout/',logout,name='logout'),
    path('signout/',signout),
    path('manage/category/',category),
    path('manage/delete-deta/<int:id>/',delete_deta,name='delete_deta'),
    path('manage/edit/<int:id>',catEdit,),
    path('manage/articles/',artlist,name="artList"),
    path('manage/artical/create',artCreate,name="articalesCreate"),
    path('manage/artList/delete/<int:id>',artdelete,name='artdelete'),
    path('manage/article_edit/<int:id>/', artEdit, name='article_edit'), 
    path('oppr/', oppr),
    path('Home/',Home,name='Home'),
    path('about/',about,name='about'),
    path('silect/',silect,name='silect'),
    path('Services/',Services,name='Services'),
    path('contact/',contact,name='contact'),
    path('articale/',articale,name='articale'),   
    path('viweall/',viweall,name='viweall'),
    path('articlee/',articlee,name='articlee'),
    path('articlew/',articlew,name='articlew'),
    path('prodect/<int:id>',product_views,name='product_views'),
    
    
   
                         
   


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += staticfiles_urlpatterns()