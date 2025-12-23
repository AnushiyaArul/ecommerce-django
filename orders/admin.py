from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'branch', 'status', 'delivery_person')
    list_filter = ('status', 'branch')
