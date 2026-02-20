from random import choices
from django.db import models


# Create your models here.

class purchaseModel(models.Model):

    purchasedate = models.DateTimeField(null=True,blank=True)
    farmname = models.CharField(max_length=50)
    farmcontact = models.IntegerField(max_length=10)
    chickenlist = (('saguna','saguna'),('baramati agro','baramati agro'))
    chickentype = models.CharField(choices=chickenlist)
    quentity = models.IntegerField()
    weight = models.IntegerField()
    totalamount = models.IntegerField()

    amountchoise = (('paid','paid'),('due','due'))
    amountstatus = models.CharField(choices=amountchoise)
    


    
    