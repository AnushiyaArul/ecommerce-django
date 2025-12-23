from django.shortcuts import render
from accounts.decorators import role_required
from .models import Product

@role_required(['VENDOR'])
def vendor_product_list(request):
    products = Product.objects.filter(vendor=request.user)
    return render(request, 'products/vendor_products.html', {
        'products': products
    })
