from django.urls import path
from .views import shop_add_view,shop_list_view

urlpatterns = [
    
    path('add_shop/',shop_add_view , name='shop_add'),
    path('shop_list/',shop_list_view , name='shop_list'),
]
