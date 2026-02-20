from django.urls import path
from .views import add_dealer_view,dealer_list_view,dealer_update_view,dealer_delete_view


urlpatterns = [
    
    path('add_dealers/',add_dealer_view , name='dealer_add'),
    path('dealer_list/',dealer_list_view, name='dealer_list'),
    path('dealer_update/<int:id>',dealer_update_view, name='dealer_update'),
    path('dealer_delete/<int:id>',dealer_delete_view, name='dealer_delete'),

]
