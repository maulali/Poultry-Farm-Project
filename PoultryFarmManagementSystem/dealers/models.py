from django.db import models

# Create your models here.

class DealerAdd(models.Model):
    dealername = models.CharField(max_length=50)
    farmname = models.CharField(max_length=50)
    contact = models.IntegerField(max_length=10)
    address = models.CharField(max_length=200)


    