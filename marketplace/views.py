from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Listing, Category, FarmerProfile, Review
from orders.models import Order
from notifications.sms import dispatch_order_notification


def home(request):
    listings = Listing.objects.filter(status='available').select_related('farmer', 'category')
    categories = Category.objects.all()
    # Search & filter
    q = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    state = request.GET.get('state', '')
    if q:
        listings = listings.filter(Q(title__icontains=q) | Q(description__icontains=q))
    if category_id:
        listings = listings.filter(category_id=category_id)
    if state:
        listings = listings.filter(farmer__state__icontains=state)
    return render(request, 'marketplace/home.html', {
        'listings': listings, 'categories': categories,
        'query': q, 'selected_category': category_id, 'selected_state': state,
    })


def listing_detail(request, pk):
    listing = get_object_or_404(Listing, pk=pk)
    reviews = listing.farmer.reviews.order_by('-created_at')[:5]
    return render(request, 'marketplace/listing_detail.html', {
        'listing': listing, 'reviews': reviews
    })


@login_required
def place_order(request, listing_pk):
    listing = get_object_or_404(Listing, pk=listing_pk)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        delivery_address = request.POST.get('delivery_address', '')
        notes = request.POST.get('notes', '')

        if quantity < listing.min_order_quantity:
            messages.error(request, f'Minimum order is {listing.min_order_quantity} {listing.unit}.')
            return redirect('listing_detail', pk=listing_pk)

        if quantity > listing.quantity_available:
            messages.error(request, f'Only {listing.quantity_available} {listing.unit} available.')
            return redirect('listing_detail', pk=listing_pk)

        order = Order.objects.create(
            buyer=request.user,
            listing=listing,
            quantity=quantity,
            unit_price=listing.price_per_unit,
            total_price=quantity * listing.price_per_unit,
            delivery_address=delivery_address,
            notes=notes,
        )
        dispatch_order_notification(order)
        messages.success(request, f'Order #{order.order_number} placed! The farmer will be notified via SMS.')
        return redirect('order_detail', pk=order.pk)

    return render(request, 'marketplace/place_order.html', {'listing': listing})


@login_required
def farmer_dashboard(request):
    try:
        profile = request.user.farmer_profile
    except FarmerProfile.DoesNotExist:
        messages.info(request, 'Complete your farmer profile to start listing.')
        return redirect('create_farmer_profile')
    listings = profile.listings.all()
    orders = Order.objects.filter(listing__farmer=profile).select_related('buyer', 'listing').order_by('-created_at')
    return render(request, 'marketplace/farmer_dashboard.html', {
        'profile': profile, 'listings': listings, 'orders': orders
    })
