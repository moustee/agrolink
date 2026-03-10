from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'buyer', 'listing', 'quantity', 'total_price', 'status', 'created_at']
    list_filter = ['status']
    readonly_fields = ['order_number', 'created_at', 'updated_at']
