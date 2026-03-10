from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Order
from notifications.sms import dispatch_order_notification


@login_required
def order_list(request):
    if hasattr(request.user, 'farmer_profile'):
        orders = Order.objects.filter(listing__farmer=request.user.farmer_profile)
    else:
        orders = Order.objects.filter(buyer=request.user)
    return render(request, 'orders/list.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'orders/detail.html', {'order': order})


@login_required
def update_order_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    new_status = request.POST.get('status')
    valid_statuses = dict(Order.STATUS_CHOICES).keys()

    if new_status not in valid_statuses:
        messages.error(request, 'Invalid status.')
        return redirect('order_detail', pk=pk)

    old_status = order.status
    order.status = new_status
    order.save()

    # Fire SMS notification on status change
    dispatch_order_notification(order, previous_status=old_status)

    messages.success(request, f'Order status updated to "{order.get_status_display()}".')
    return redirect('order_detail', pk=pk)
