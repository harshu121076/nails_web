from django.db import models


# Create your models here.
class AdminUserMaster(models.Model):
    Adm_Name =models.CharField(max_length=200)
    Adm_Email=models.EmailField()
    Adm_Contect=models.IntegerField() 
    Adm_Possword=models.CharField()
    Adm_Roll=models.CharField()
    Adm_Status=models.BooleanField()

class Categorymaster(models.Model):
    CtmName=models.CharField(max_length=500)
    CtmSlug=models.CharField()
    CtmStatum=models.BooleanField()
    CtmSeqno=models.IntegerField()


class Article_Master(models.Model):  
      artname=models.CharField(max_length=200) 
      artCat =models.ForeignKey(Categorymaster,on_delete=models.CASCADE)
      artTitle =models.CharField(max_length=500)
      artDesc =models.TextField()
      artImg=models.ImageField(upload_to='ArticleMaster')
      artStatus=models.BooleanField()