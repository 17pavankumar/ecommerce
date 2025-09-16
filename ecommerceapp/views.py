from django.shortcuts import render
from django.http import HttpResponse
from ecommerceapp.models import Contact,Product
from django.contrib import messages
from math import ceil

# Create your views here.
def index(request):
    # Product.objects.call
    allProds = []
    catprods = Product.objects.values('category','id')
    cats = {item['category'] for item in catprods}
    for cat in cats:
        prod = Product.objects.filter(category=cat)
        n=len(prod)
        nSlides = n //4 + ceil((n/4) - (n // 4))
        allProds.append([prod , range(1, nSlides) , nSlides])
        
    params = {'allProds' : allProds}
    return render (request, "index.html",params)

def contact(request):
    if request.method=="POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        desc = request.POST.get("desc")
        pnumber = request.POST.get("pnumber")
        myquery = Contact(name=name,email=email,desc=desc,phonenumber=pnumber)
        myquery.save() 
        messages.success(request,"we will get back to you as soon as possible...")
        return render (request, "contact.html")
    return render (request, "contact.html")

    
def about(request):
    return render (request, "about.html")

def sign_in(request):
    return render (request, "sign_in.html")


def base(request):
    return render (request, "base.html")

def checkout(request):
    return render (request, 'checkout.html')