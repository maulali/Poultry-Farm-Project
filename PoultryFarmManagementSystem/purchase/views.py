from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import purchaseModel
from  stock.models import StockModel

# Create your views here.

# purchase_add_view

def purchase_add_view(request):

    if request.method == 'POST':

        purchasedate = request.POST.get('purchasedate')
        farmname = request.POST.get('farmname')
        farmcontact = request.POST.get('farmcontact')
        chickentype = request.POST.get('chickentype')
        quentity = request.POST.get('quentity')
        weight = float(request.POST.get('weight'))
        totalamount = request.POST.get('totalamount')
        amountstatus = request.POST.get('amountstatus')


        purchaseModel.objects.create(
            purchasedate=purchasedate,
            farmname=farmname,
            farmcontact=farmcontact,
            chickentype=chickentype,
            quentity=quentity,
            weight=weight,
            totalamount=totalamount,
            amountstatus=amountstatus
        )
        
        stock = StockModel.objects.first()

        if stock:
            stock.total_weight += weight
        else:
            stock = StockModel.objects.create(total_weight=weight)
            
        stock.save()

        return redirect('stock_dashboard')
    

    return render(request,'purchase/purchase_adds.html')



def purchase_list_view(request):
    purchasedata = purchaseModel.objects.all()

    return render(request,'purchase/purchase_list.html',{'purchasedata':purchasedata})



def purchase_update_view(request,id):
    purchasedata = purchaseModel.objects.get(id=id)

    if request.method == 'POST':

        purchasedata.purchasedate = request.POST.get('purchasedate')
        purchasedata.farmname = request.POST.get('farmname')
        purchasedata.farmcontact = request.POST.get('farmcontact')
        purchasedata.chickentype = request.POST.get('chickentype')
        purchasedata.quentity = request.POST.get('quentity')
        purchasedata.weight = float(request.POST.get('weight'))
        purchasedata.totalamount = request.POST.get('totalamount')
        purchasedata.amountstatus = request.POST.get('amountstatus')


        purchasedata.save()
        return redirect('purchase_list')
    
    return render(request,'purchase/purchase_update.html',{'purchase':purchasedata})


def purchase_delete_view(request,id):

    delete = purchaseModel.objects.get(id=id)
    delete.delete()

    return redirect('purchase_list')
    
