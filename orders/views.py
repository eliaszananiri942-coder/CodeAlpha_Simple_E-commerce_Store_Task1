
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from cart.views import get_cart
from .models import Order, OrderItem
@login_required
def order_create(request):
    cart = get_cart(request)
    if cart.get_item_count() == 0: return redirect('cart:cart_detail')
    if request.method == 'POST':
        order = Order.objects.create(user=request.user, full_name=request.POST['full_name'], email=request.POST['email'], address=request.POST['address'], city=request.POST['city'], postal_code=request.POST['postal_code'], country=request.POST['country'], total_amount=cart.get_total())
        for item in cart.items.all(): OrderItem.objects.create(order=order, product=item.product, price=item.product.price, quantity=item.quantity)
        cart.items.all().delete()
        return redirect('orders:order_detail', order_id=order.id)
    return render(request, 'orders/order_create.html', {'cart': cart})
@login_required
def my_orders(request): return render(request, 'orders/my_orders.html', {'orders': Order.objects.filter(user=request.user).order_by('-created_at')})
@login_required
def order_detail(request, order_id): return render(request, 'orders/order_detail.html', {'order': get_object_or_404(Order, id=order_id, user=request.user)})
