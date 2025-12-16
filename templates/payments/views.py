from django.shortcuts import render
from .models import Payment

def payment_status(request, payment_id):
    payment = Payment.objects.get(id=payment_id)
    return render(request, 'payments/payment_status.html', {'payment': payment})
