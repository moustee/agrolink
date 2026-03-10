"""
SMS notification service using Africa's Talking API.
Handles all automated SMS alerts for the AgroLink platform.
"""
import logging
from django.conf import settings

logger = logging.getLogger(__name__)


def get_sms_service():
    """Initialize Africa's Talking SDK."""
    try:
        import africastalking
        africastalking.initialize(settings.AT_USERNAME, settings.AT_API_KEY)
        return africastalking.SMS
    except Exception as e:
        logger.warning(f"Africa's Talking SDK not available: {e}")
        return None


def send_sms(phone_number: str, message: str) -> bool:
    """
    Send an SMS via Africa's Talking.
    Returns True on success, False on failure.
    """
    if not phone_number or not message:
        return False

    # Normalize Nigerian phone numbers
    phone = phone_number.strip()
    if phone.startswith('0'):
        phone = '+234' + phone[1:]
    elif not phone.startswith('+'):
        phone = '+234' + phone

    sms = get_sms_service()
    if not sms:
        logger.info(f"[SMS MOCK] To: {phone} | Message: {message}")
        return True  # Silent fail in dev

    try:
        response = sms.send(message, [phone])
        logger.info(f"SMS sent to {phone}: {response}")
        return True
    except Exception as e:
        logger.error(f"SMS failed to {phone}: {e}")
        return False


# ── Order notification messages ──────────────────────────────────────────────

def notify_order_placed(order):
    """Notify farmer when a new order is placed."""
    farmer_phone = order.listing.farmer.user.phone
    buyer_name = order.buyer.get_full_name() or order.buyer.username
    message = (
        f"AgroLink: New order #{order.order_number}!\n"
        f"Buyer: {buyer_name}\n"
        f"Product: {order.listing.title}\n"
        f"Qty: {order.quantity} {order.listing.unit}\n"
        f"Total: ₦{order.total_price:,.0f}\n"
        f"Login to confirm the order."
    )
    return send_sms(farmer_phone, message)


def notify_order_confirmed(order):
    """Notify buyer when farmer confirms their order."""
    buyer_phone = order.buyer.phone
    farmer_name = order.listing.farmer.farm_name
    message = (
        f"AgroLink: Order #{order.order_number} confirmed! ✅\n"
        f"Farmer: {farmer_name}\n"
        f"Product: {order.listing.title}\n"
        f"Your order is being prepared. We'll notify you when it ships."
    )
    return send_sms(buyer_phone, message)


def notify_order_shipped(order):
    """Notify buyer when order is on its way."""
    buyer_phone = order.buyer.phone
    message = (
        f"AgroLink: Order #{order.order_number} is on its way! 🚚\n"
        f"Product: {order.listing.title}\n"
        f"Delivery to: {order.delivery_address[:80]}\n"
        f"Contact us if you have questions."
    )
    return send_sms(buyer_phone, message)


def notify_order_delivered(order):
    """Notify buyer of delivery and request review."""
    buyer_phone = order.buyer.phone
    message = (
        f"AgroLink: Order #{order.order_number} delivered! 🎉\n"
        f"Thank you for using AgroLink.\n"
        f"Please rate your experience with {order.listing.farmer.farm_name}."
    )
    return send_sms(buyer_phone, message)


def notify_order_cancelled(order, reason=''):
    """Notify buyer of cancellation."""
    buyer_phone = order.buyer.phone
    message = (
        f"AgroLink: Order #{order.order_number} was cancelled.\n"
        f"{'Reason: ' + reason if reason else ''}\n"
        f"Visit AgroLink to find other farmers."
    )
    return send_sms(buyer_phone, message)


def dispatch_order_notification(order, previous_status=None):
    """
    Dispatch the correct SMS notification based on order status change.
    Call this whenever an order status is updated.
    """
    handlers = {
        'pending': notify_order_placed,
        'confirmed': notify_order_confirmed,
        'shipped': notify_order_shipped,
        'delivered': notify_order_delivered,
        'cancelled': notify_order_cancelled,
    }
    handler = handlers.get(order.status)
    if handler:
        return handler(order)
    return False
