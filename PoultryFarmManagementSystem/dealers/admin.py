from django.contrib import admin
from .models import DealerAdd

# Register your models here.

class DealerAdminView(admin.ModelAdmin):
    list_display = ('dealername','farmname','contact','address')


admin.site.register(DealerAdd,DealerAdminView)