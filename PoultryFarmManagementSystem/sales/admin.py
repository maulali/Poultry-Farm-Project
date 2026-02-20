from django.contrib import admin
from .models import saleModel


# Register your models here.

class saleAdmin(admin.ModelAdmin):
    list_display = ['shopname','ownername','weight','quentity','payment']


admin.site.register(saleModel,saleAdmin)