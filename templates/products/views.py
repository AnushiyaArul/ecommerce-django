from django.shortcuts import render, get_object_or_404
from .models import Product, Category  # import your models

def product_list(request, slug=None):
    category = None
    products = Product.objects.all()
    if slug:
        category = get_object_or_404(Category, slug=slug)
        products = products.filter(category=category)
    return render(request, 'products/product_list.html', {
        'category': category,
        'products': products
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'products/product_detail.html', {'product': product})
