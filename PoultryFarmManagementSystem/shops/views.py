from django.shortcuts import render,redirect
from .models import shopAddModel

# Create your views here.

# shop add view
def shop_add_view(request):

    if request.method == "POST":
        shopname = request.POST.get('shopname')
        shopno = request.POST.get('shopno')
        shopownername = request.POST.get('shopownername')
        owneraddharno = request.POST.get('addharno')
        ownercontact = request.POST.get('ownercontact')
        shopaddress = request.POST.get('shopaddress')


        shop = shopAddModel.objects.create(
            shopname=shopname,
            shopno=shopno,
            shopownername=shopownername,
            owneraddharno=owneraddharno,
            ownercontact=ownercontact,
            shopaddress=shopaddress,
        )
        shop.save()
        print("Shop Added succefully")
        return redirect('home')


    return render(request,'shops/shop_add.html')


# shop list 

def shop_list_view(request):

    shopList = shopAddModel.objects.all()

    return render(request,'shops/shop_list.html',{'shopdata':shopList})