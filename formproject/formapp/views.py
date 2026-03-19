from django.shortcuts import render, redirect
from formapp.models import employee
from formapp.models import Product
from formapp.forms import employeeforms
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
import os

# Create your views here.

def register(request):
    form = employeeforms()
    return render(request, 'addemployee.html', {'form':form})

def addemployee(request):
    if request.method == 'POST':
        form = employeeforms(request.POST)
        form.save()
        subject = "Application for Employee Registration"
        message = "We have recieved your application for employee registration"
        recipient = form.cleaned_data.get('emp_email')
        send_mail(subject,message,settings.EMAIL_HOST_USER,[recipient])
        return redirect('showemployee')
    return render(request, 'addemployee.html')

def showemployee(request):
    employees = employee.objects.all()
    return render(request, 'showemployee.html', {'emp':employees})

def deleteemployee(request,pk):
    employees = employee.objects.get(id=pk)
    employees.delete()
    return redirect('showemployee')

def editemployee(request,pk):
    empl = employee.objects.get(id=pk)
    form = employeeforms(instance=empl)
    if request.method == 'POST':
        form = employeeforms(request.POST, instance=empl)
        if form.is_valid():
            form.save()
            return redirect('showemployee')
    return render(request, 'editemployee.html', {'form':form})

def new(request):
    return render(request, 'mail.html')

def newemployee(request):
    if request.method == 'POST':
        name = request.POST['emp_name']
        email = request.POST['emp_email']
        password = request.POST['emp_password']
        subject = "Application for Employee Registration"
        message = f"Hello, your username is {name},and password is {password}."
        recipient = email
        send_mail(subject,message,settings.EMAIL_HOST_USER,[recipient])
        return redirect('new')
    return render(request, 'mail.html')

def addproduct(request):
    return render(request, 'addproduct.html')

def productadd(request):
    if request.method == 'POST':
        p_name = request.POST['prd_name']
        p_price = request.POST['prd_price']
        p_quantity = request.POST['prd_quantity']
        p_image = request.FILES.get('prd_image')

        prd = Product(product_name=p_name, product_price=p_price, product_quantity=p_quantity, product_image=p_image)
        prd.save()
        return redirect('showproducts')
    return render(request, 'addproduct.html')

def showproducts(request):
    products = Product.objects.all()
    return render(request, 'allproducts.html', {"product":products})

def deleteproduct(request,pk):
    prd = Product.objects.get(id=pk)
    if prd.product_image and os.path.isfile(prd.product_image.path):
        os.remove(prd.product_image.path)

        prd.delete()
        return redirect('showproducts')
    return render(request, 'allproduct.html')

def editproduct(request,pk):
    prd = Product.objects.get(id=pk)
    return render(request, 'editproduct.html', {"product":prd})

def updateproduct(request,pk):
    if request.method == 'POST':
        prd = Product.objects.get(id=pk)
        prd.product_name = request.POST['prd_name']
        prd.product_price = request.POST['prd_price']
        prd.product_quantity = request.POST['prd_quantity']
        if  len(request.FILES)!=0:
            if len(prd.product_image)>0:
                os.remove(prd.product_image.path)
            prd.product_image = request.FILES.get('prd_image')
        prd.save()
        return redirect('showproducts')
    return render(request, 'editproduct.html')


def home(request):
    return render(request, 'home.html')

def userlogin(request):
    return render(request, 'login.html')

def signup(request):
    return render(request, 'signup.html')
#  login_required method
@login_required(login_url='userlogin')
def about(request):
    return render(request, 'about.html')

    # session method

    # if 'userid' in request.session:
    #     return render(request, 'about.html')
    # else:
    #     return render(request, 'login.html')

    # is_authenticated method
    # if request.user.is_authenticated:
    #     return render(request, 'about.html')
    # else:
    #     return render(request, 'login.html')

       

def useradd(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        cpassword = request.POST['cpassword']

        if password==cpassword:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'This user already exists !!!')
                return redirect('signup')
            else:
                user = User.objects.create_user(
                    first_name = first_name,
                    last_name = last_name,
                    username = username,
                    email = email,
                    password = password
                )

                user.save()
        else:
            messages.info(request, 'Password doesnot match !!!')
            return redirect('signup')
        return redirect('userlogin')
    return render(request, 'signup.html')


def userlogin(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            if user.is_staff == 1:
                auth.login(request, user)
                messages.info(request, f'Welcome {username}')
                return redirect('adminhome')
            else:
                auth.login(request, user)
                messages.info(request, f'Welcome {username}')
                return redirect('about')       
        else:
            messages.info(request, 'Invalid username or password !!!')
            return redirect('userlogin')
    return render(request, 'login.html')


def logout(request):
    # session method
    # request.session["userid"] = ""
    
    # is_authenticated method
    if request.user.is_authenticated:
        auth.logout(request)
    return redirect('home')


def adminhome(request):
    return render(request, 'adminhome.html')
    