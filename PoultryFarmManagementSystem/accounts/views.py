from genericpath import exists
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate

# Create your views here.

#---------------------home view-------------------- 

def home_view(request):
    return render(request,'accounts/home.html')


# -------------------loginFunc--------------------
def login_view(request):

    if request.method == 'POST':
        username = request.POST.get('uname')
        password = request.POST.get('pass')


        user = authenticate(username=username,password=password)

        if user is None:
            print("User Does Not Exists")
            return redirect('login')

        else: 
            login(request,user)
            print("User Login")
            return redirect('home')

    return render(request,'accounts/login.html')



# --------------------registerFunc------------------------
def register_view(request):
    if request.method == 'POST':

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')


        if not User.objects.filter(username=username).exists():
            print("user already exists in database")
        
        user = User.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
        )

        user.set_password(password)
        user.save()
        print("Data Added Succefully")
        
        return redirect('login')

    return render(request,'accounts/register.html')


#----------------Logout -----------------------------

def logout_view(request):
        
    return redirect('login')

