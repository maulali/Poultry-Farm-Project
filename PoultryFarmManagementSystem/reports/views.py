from django.shortcuts import render

# Create your views here.


def daily_reports_view(request):
    return render(request,'reports/daily_reports.html')