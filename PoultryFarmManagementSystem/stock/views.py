
from django.shortcuts import render,redirect
from django.db.models import Sum
from sales.models import saleModel
from .models import StockModel
from purchase.models import purchaseModel

# Create your views here.


def stock_dashboard_view(request):

    stock = StockModel.objects.first()


   
# 🔵 Total Purchase Weight
    total_purchase = purchaseModel.objects.aggregate(
        total=Sum('weight')
    )['total'] or 0


    total_sale = saleModel.objects.aggregate(total=Sum('weight'))['total'] or 0



    return render(request,'stock/stock_dashboard.html',{'stock':stock,'total_purchase':total_purchase,'total_sale':total_sale})