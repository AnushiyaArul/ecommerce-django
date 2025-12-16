from django.shortcuts import render, redirect
from .models import Order
from cart.models import CartItem
from django.contrib.auth.decorators import login_required

@login_required
def create_order(request):
    items = CartItem.objects.filter(user=request.user)
    if not items:
        return redirect('cart:view_cart')
    total = sum(item.total_price() for item in items)
    order = Order.objects.create(user=request.user, total_price=total)
    order.items.set(items)
    items.delete()  # Clear cart
    return render(request, 'orders/order_success.html', {'order': order})
