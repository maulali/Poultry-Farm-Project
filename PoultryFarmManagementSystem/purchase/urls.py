from django.urls import path
from .views import purchase_add_view,purchase_delete_view,purchase_list_view,purchase_update_view


urlpatterns = [
    
    path('purchase_add/',purchase_add_view , name='purchase_add'),
    path('purchase_list/',purchase_list_view,name= 'purchase_list'),
    path('purchase_delete/<int:id>',purchase_delete_view , name='purchase_delete'),
    path('purchase_update/<int:id>',purchase_update_view , name='purchase_update'),
]
