from django.shortcuts import render,redirect
from django.views import View
from shop.models import Category
from shop.models import Product
#ALL Categories
class CategoryView(View):
    def get(self,request):
        c=Category.objects.all()
        context={'categories':c}
        return render(request,'categories.html',context)


#ALL products under a specific Category
class CategoryProducts(View):
    def get(self,request,i):
        c=Category.objects.get(id=i)
        context={'category':c}
        return render(request,'products.html',context)




from shop.forms import SignUpForm
class Register(View):
    def get(self,request):
        form_instance=SignUpForm()
        context={'form':form_instance}
        return render(request,'register.html',context)
    def post(self, request):
        form_instance=SignUpForm(request.POST, request.FILES)
        if form_instance.is_valid():

           form_instance.save()  # for making the code simpler
           return redirect('shop:categories')
        return render(request, 'register.html', {'form': form_instance})

from shop.forms import LoginForm,ProductForm,CategoryForm
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
class Login(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html', context)

    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data  # data after validation
            print(data)
            u = data['username']  # reads the username from cleaned data and assigns to variable u
            p = data['password']  # reads the password from cleaned data and assigns to variable p
            # authenticate/login/logout ---built in functions defined inside contrib.auth import login,authenticate
            user = authenticate(username=u, password=p)

            if user.is_superuser==True:
                 login(request, user)
                 return redirect('shop:categories')
            elif user and user.is_superuser==False:
                 login(request, user)
                 return redirect('shop:categories')

            else:
                  messages.error(request, ' Invalid user credentials')
                  return redirect('shop:login')

class Logout(View):
        def get(self, request):
            logout(request)
            return redirect('shop:login')

from shop.models import Product
class ProductDetail(View):
    def get(self,request,i):
        p = Product.objects.get(id=i)
        context = {'product': p}
        return render(request,'productdetail.html',context)
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required

#decorator function -admin_required

from shop.decorators import admin_required

@method_decorator(admin_required,name="dispatch")
@method_decorator(login_required,name="dispatch")
class AddCategories(View):
    def get(self,request):
        form_instance=CategoryForm()
        context={'form':form_instance}
        return render(request,'addcategories.html',context)
    def post(self,request):
        form_instance=CategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:categories')

@method_decorator(admin_required,name="dispatch")
@method_decorator(login_required,name="dispatch")
class AddProducts(View):
     def get(self,request):
         form_instance = ProductForm()
         context = {'form': form_instance}
         return render(request,'addproducts.html',context)

     def post(self, request):
         form_instance = ProductForm(request.POST, request.FILES)
         if form_instance.is_valid():
             form_instance.save()
             return redirect('shop:categories')

from shop.forms import StockForm
@method_decorator(admin_required,name="dispatch")
@method_decorator(login_required,name="dispatch")
class AddStock(View):
    def post(self,request, i):
        p = Product.objects.get(id=i)
        form_instance = StockForm(request.POST,instance=p)
        if form_instance.is_valid():
            form_instance.save()  # for making the code simpler
            return redirect('shop:categories')
    def get(self,request,i):
        p=Product.objects.get(id=i)
        form_instance=StockForm(instance=p)
        context={'form':form_instance}
        return render(request,"addstock.html",context)






