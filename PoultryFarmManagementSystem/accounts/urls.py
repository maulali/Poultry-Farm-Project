from django.urls import path
from .views import login_view, register_view,home_view , logout_view

urlpatterns = [
    

    path('logout/', logout_view, name = 'logout'),
    path("",login_view, name= 'login'),
    path("register/",register_view , name='register')
]
