
from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product
from .models import Cart, CartItem
def get_cart(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key: request.session.create()
        cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart
def cart_detail(request): return render(request, 'cart/cart_detail.html', {'cart': get_cart(request)})
def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = get_cart(request)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created: cart_item.quantity += 1; cart_item.save()
    return redirect('cart:cart_detail')
def cart_remove(request, item_id):
    get_object_or_404(CartItem, id=item_id).delete()
    return redirect('cart:cart_detail')
def cart_update(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0: cart_item.quantity = quantity; cart_item.save()
        else: cart_item.delete()
    return redirect('cart:cart_detail')
