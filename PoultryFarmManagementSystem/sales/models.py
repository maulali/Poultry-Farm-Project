from django.db import models

# Create your models here.


class saleModel(models.Model):
    shopname = models.CharField(max_length=100)
    ownername = models.CharField(max_length=100)
    weight = models.FloatField()
    quentity = models.IntegerField()
    amount = models.IntegerField()

    CHOISES = [('paid','paid'),('due','due')]
    payment = models.CharField(choices=CHOISES)

    


