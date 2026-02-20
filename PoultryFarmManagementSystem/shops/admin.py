from django.contrib import admin
from .models import shopAddModel

# Register your models here.


class shopAddAdmin(admin.ModelAdmin):
    list_display = ['shopname','shopno','shopownername','owneraddharno','ownercontact','shopaddress']


admin.site.register(shopAddModel,shopAddAdmin)