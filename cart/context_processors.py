
from .models import Cart
def cart_total(request):
    try:
        if request.user.is_authenticated: cart = Cart.objects.get(user=request.user)
        elif request.session.session_key: cart = Cart.objects.get(session_key=request.session.session_key)
        else: return {'cart_total': 0, 'cart_count': 0}
        return {'cart_total': cart.get_total(), 'cart_count': cart.get_item_count()}
    except: return {'cart_total': 0, 'cart_count': 0}
