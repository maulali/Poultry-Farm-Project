from django.urls import path
from .views import daily_reports_view


urlpatterns = [
    
    path('daily_reports/',daily_reports_view, name='daily_report_view')
]
