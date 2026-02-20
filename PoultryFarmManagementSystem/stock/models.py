from django.db import models

# Create your models here.

class StockModel(models.Model):
    total_weight = models.FloatField(default=00)


    def __str__(self):
        return f"Total Stock : {self.total_weight} KG"
    