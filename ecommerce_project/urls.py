
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from products import views as product_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', product_views.product_list, name='home'),
    path('products/', include('products.urls')),
    path('accounts/', include('accounts.urls')),
    path('cart/', include('cart.urls')),
    path('orders/', include('orders.urls')),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Debug view to check images
from products.models import Product
from django.shortcuts import render
def debug_images(request):
    return render(request, 'debug_images.html', {'products': Product.objects.all()})

urlpatterns += [path('debug/', debug_images, name='debug')]

# Simple test page
from django.shortcuts import render
def simple_test(request):
    return render(request, 'simple_test.html')

urlpatterns += [path('test/', simple_test, name='test')]
