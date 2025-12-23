from django.db import models
from django.contrib.auth.models import User
from products.models import Product
from accounts.models import Branch

class Order(models.Model):
    STATUS_CHOICES = [
        ('PLACED', 'Placed'),
        ('ASSIGNED', 'Assigned'),
        ('OUT_FOR_DELIVERY', 'Out for Delivery'),
        ('DELIVERED', 'Delivered'),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=255)
    address = models.TextField()
    delivery_person = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True
    )
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='PLACED')

    def __str__(self):
        return f"Order #{self.id}"
