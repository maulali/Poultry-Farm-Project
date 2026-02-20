from django.urls import path
from .views import sale_add_view,sale_list_view


urlpatterns = [
    
    path('sales_add/',sale_add_view, name='sale_add'),
    path('sales_list/',sale_list_view, name='sale_list'),
]
