from django.db import models

# Create your models here.
class AdminUserMaster(models.Model):
    admName=models.CharField(max_length=500)
    admEmail=models.CharField(max_length=500)
    admPassword=models.CharField(max_length=100)
    admStatus=models.BooleanField(default=True)