from django.contrib import admin
from .models import Category, FarmerProfile, Listing, Review

admin.site.register(Category)

@admin.register(FarmerProfile)
class FarmerAdmin(admin.ModelAdmin):
    list_display = ['farm_name', 'user', 'location', 'state', 'is_verified', 'rating']

@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ['title', 'farmer', 'price_per_unit', 'unit', 'quantity_available', 'status']
    list_filter = ['status', 'category']

admin.site.register(Review)
