from django.shortcuts import render

from .models import Product


def home(request):
    hero_product = Product.objects.first()
    return render(request, 'shop/home.html', {'hero_product': hero_product})


def catalog(request):
    products = Product.objects.all()
    return render(request, 'shop/catalog.html', {'products': products})
