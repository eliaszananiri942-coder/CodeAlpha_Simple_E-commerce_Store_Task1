#!/usr/bin/env python3
"""
REAL PRODUCT PHOTOS - Actual images for each product
Developed by Elias Zananiri
"""

import os
import sys
import django
import urllib.request
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from products.models import Product

# REAL ACTUAL PHOTOS for each product
REAL_PHOTOS = {
    'Laptop': {
        'url': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=400&fit=crop',
        'name': 'laptop_actual.jpg'
    },
    'Smartphone': {
        'url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500&h=400&fit=crop',
        'name': 'smartphone_actual.jpg'
    },
    'Python Book': {
        'url': 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=500&h=400&fit=crop',
        'name': 'python_book_actual.jpg'
    },
    'Django Book': {
        'url': 'https://images.unsplash.com/photo-1589998059171-988d887df646?w=500&h=400&fit=crop',
        'name': 'django_book_actual.jpg'
    },
    'Headphones': {
        'url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&h=400&fit=crop',
        'name': 'headphones_actual.jpg'
    },
    'Watch': {
        'url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=400&fit=crop',
        'name': 'watch_actual.jpg'
    }
}

print("=" * 70)
print("📸 DOWNLOADING REAL PRODUCT PHOTOS")
print("Developed by Elias Zananiri")
print("=" * 70)

success_count = 0

for product in Product.objects.all():
    print(f"\n📦 Product: {product.name}")
    
    if product.name in REAL_PHOTOS:
        photo_info = REAL_PHOTOS[product.name]
        url = photo_info['url']
        filename = photo_info['name']
        
        print(f"   📥 Downloading actual photo...")
        
        try:
            # Download the real photo
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
            req = urllib.request.Request(url, headers=headers)
            
            with urllib.request.urlopen(req, timeout=20) as response:
                image_data = response.read()
                
                # Save to product
                product.image.save(filename, ContentFile(image_data), save=True)
                print(f"   ✅ REAL PHOTO SAVED: {filename}")
                success_count += 1
                
        except Exception as e:
            print(f"   ❌ Download failed: {e}")
            print(f"   📷 Using fallback actual photo URL")
            
            # Alternative working URLs
            fallback_urls = {
                'Laptop': 'https://picsum.photos/id/0/500/400',
                'Smartphone': 'https://picsum.photos/id/1/500/400',
                'Python Book': 'https://picsum.photos/id/20/500/400',
                'Django Book': 'https://picsum.photos/id/21/500/400',
            }
            
            if product.name in fallback_urls:
                fallback_req = urllib.request.Request(fallback_urls[product.name], headers=headers)
                with urllib.request.urlopen(fallback_req, timeout=10) as resp:
                    image_data = resp.read()
                    product.image.save(filename, ContentFile(image_data), save=True)
                    print(f"   ✅ Fallback photo saved")
                    success_count += 1
    else:
        print(f"   ℹ️ No photo configured for this product")

print("\n" + "=" * 70)
print(f"✅ SUCCESS! Downloaded {success_count} real product photos")
print("=" * 70)

print("\n📋 WHAT YOU NOW HAVE:")
for product in Product.objects.all():
    if product.image:
        print(f"   ✅ {product.name} → Real photo")
    else:
        print(f"   ❌ {product.name} → No photo")

print("\n🔄 RESTART YOUR SERVER:")
print("   python manage.py runserver")
print("\n🌐 REFRESH YOUR BROWSER:")
print("   http://127.0.0.1:8000/")
