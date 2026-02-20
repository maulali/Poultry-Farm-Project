from django.shortcuts import redirect, render
from .models import DealerAdd

# Create your views here.


#add dealer view

def add_dealer_view(request):

    if request.method == 'POST':
        dealername = request.POST.get('dealername')
        farmname = request.POST.get('farmname')
        contact = request.POST.get('contact')
        address = request.POST.get('address')


        if DealerAdd.objects.filter(farmname=farmname).exists():
            print("dealer exists")
            return redirect('dealer_add')
        

        
        dealer = DealerAdd.objects.create(
                dealername=dealername,
                farmname=farmname,
                contact=contact,
                address=address,
            )       
        dealer.save()
        print("Data Added Succefully")
        return redirect('home')

    return render(request,'dealers/dealer_add.html')




# ----------------Dealer List -----------------------

def dealer_list_view(request):
    dealer_list = DealerAdd.objects.all()

    return render(request,'dealers/dealer_list.html',{'dealerList' : dealer_list})


def dealer_update_view(request,id):

    dealerdata = DealerAdd.objects.get(id=id)
    
    if request.method == 'POST':
        
        dealerdata.dealername = request.POST.get('dealername')
        dealerdata.farmname = request.POST.get('farmname')
        dealerdata.contact = request.POST.get('contact')
        dealerdata.address = request.POST.get('address')


        dealerdata.save()


        return redirect('dealer_list')
    
    return render(request,'dealers/dealer_update.html',{'dealerdata':dealerdata})


# dealer Delete


def dealer_delete_view(request,id):
    dealerdata = DealerAdd.objects.get(id=id)

    dealerdata.delete()

    return redirect('dealer_list')


