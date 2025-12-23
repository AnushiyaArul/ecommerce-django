
from django.urls import path
from .views import vendor_product_list

urlpatterns = [
    path('vendor/', vendor_product_list, name='vendor-products'),
]
