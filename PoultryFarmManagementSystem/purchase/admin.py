from django.contrib import admin
from .models import purchaseModel

# Register your models here.

class purchaseAdmin(admin.ModelAdmin):
    list_display = ('purchasedate','farmname','farmcontact','chickentype','quentity','weight','totalamount','amountstatus')


admin.site.register(purchaseModel,purchaseAdmin)