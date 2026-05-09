from django.shortcuts import render
from django.http import JsonResponse
from .models import Product, Category


def index(request):
    products = Product.objects.select_related('category').all()
    return render(request, 'myapp/index.html', {'products': products})


def api_products(request):
    products = list(
        Product.objects.values('id', 'name', 'price', 'stock', 'category__name')
    )
    return JsonResponse({'products': products})
