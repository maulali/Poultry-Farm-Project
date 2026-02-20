from enum import auto
from django.db import models

# Create your models here.


class shopAddModel(models.Model):

    shopname = models.CharField(max_length=50)
    shopno = models.IntegerField(null=auto)
    shopownername = models.CharField(max_length=50)
    owneraddharno = models.IntegerField(max_length=12)
    ownercontact = models.IntegerField(max_length=10)
    shopaddress = models.CharField(max_length=200)
    
     