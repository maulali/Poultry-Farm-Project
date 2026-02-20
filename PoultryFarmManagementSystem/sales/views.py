from django.shortcuts import render,redirect
from stock.models import StockModel
from .models import saleModel

# Create your views here.


def sale_add_view(request):

    if request.method == "POST":
        shopname = request.POST.get('shopname')
        ownername = request.POST.get('ownername')
        weight = float(request.POST.get('weight'))
        quentity = request.POST.get('quentity')
        amount = request.POST.get('amount')
        payment = request.POST.get('payment')

        stock = StockModel.objects.first()

        if not stock or stock.total_weight < weight:
            print("Stock is Insufficient")
            return redirect('stock_dashboard')


        saleModel.objects.create(
            shopname=shopname,
            ownername=ownername,
            weight=weight,
            quentity=quentity,
            amount = amount,
            payment=payment
        )


        stock.total_weight -= weight
        stock.save()

        

        return redirect('stock_dashboard')
        


    return render(request,'sales/sale_add.html')


def sale_list_view(request):
    salelist = saleModel.objects.all()

    return render(request,'sales/sale_list.html',{'salelist':salelist})
