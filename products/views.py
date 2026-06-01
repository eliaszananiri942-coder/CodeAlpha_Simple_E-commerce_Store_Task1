
from django.shortcuts import render, get_object_or_404
from .models import Product
def product_list(request):
    return render(request, 'products/product_list.html', {'products': Product.objects.all()})
def product_detail(request, slug):
    return render(request, 'products/product_detail.html', {'product': get_object_or_404(Product, slug=slug)})
