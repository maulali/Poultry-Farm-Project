from django.urls import path
from .views import stock_dashboard_view


urlpatterns = [
    
    path('stock_dashboard/',stock_dashboard_view , name='stock_dashboard')
]
