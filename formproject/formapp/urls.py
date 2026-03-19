from django.urls import path
from .import views

urlpatterns = [
    path('', views.register, name='register'),
    path('addemployee', views.addemployee, name='addemployee'),
    path('showemployee', views.showemployee, name='showemployee'),
    path('deleteemployee/<int:pk>', views.deleteemployee, name='deleteemployee'),
    path('editemployee/<int:pk>', views.editemployee, name='editemployee'),
    path('new', views.new, name='new'),
    path('newemployee', views.newemployee, name='newemployee'),
    path('addproduct', views.addproduct, name='addproduct'),
    path('productadd', views.productadd, name='productadd'),
    path('showproducts', views.showproducts, name='showproducts'),
    path('deleteproduct/<int:pk>', views.deleteproduct, name='deleteproduct'),
    path('deleteproduct/<int:pk>', views.deleteproduct, name='deleteproduct'),
    path('editproduct/<int:pk>', views.editproduct, name='editproduct'),
    path('updateproduct/<int:pk>', views.updateproduct, name='updateproduct'),

    path('home', views.home, name='home'),
    path('userlogin', views.userlogin, name='userlogin'),
    path('signup', views.signup, name='signup'),
    path('about', views.about, name='about'),
    path('useradd', views.useradd, name='useradd'),
    path('userlogin', views.userlogin, name='userlogin'),
    path('logout', views.logout, name='logout'),
    path('adminhome', views.adminhome, name='adminhome'),


    
]