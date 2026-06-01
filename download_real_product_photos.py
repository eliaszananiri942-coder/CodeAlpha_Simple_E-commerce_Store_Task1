#!/usr/bin/env python3
"""
DOWNLOAD REAL PRODUCT PHOTOS FROM UNSPLASH
Developed by Elias Zananiri
"""

import os
import sys
import django
import urllib.request
import urllib.parse
from io import BytesIO
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from products.models import Product

# REAL product images from Unsplash (high-quality, free stock photos)
REAL_IMAGES = {
    'Laptop': {
        'url': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600',
        'filename': 'laptop_real.jpg'
    },
    'Smartphone': {
        'url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600',
        'filename': 'smartphone_real.jpg'
    },
    'Python Book': {
        'url': 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=600',
        'filename': 'python_book_real.jpg'
    },
    'Django Book': {
        'url': 'https://images.unsplash.com/photo-1589998059171-988d887df646?w=600',
        'filename': 'django_book_real.jpg'
    },
    'Headphones': {
        'url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600',
        'filename': 'headphones_real.jpg'
    },
    'Smart Watch': {
        'url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600',
        'filename': 'watch_real.jpg'
    },
    'Camera': {
        'url': 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=600',
        'filename': 'camera_real.jpg'
    },
    'Shoes': {
        'url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600',
        'filename': 'shoes_real.jpg'
    },
    'Coffee Mug': {
        'url': 'https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=600',
        'filename': 'mug_real.jpg'
    },
    'Backpack': {
        'url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600',
        'filename': 'backpack_real.jpg'
    }
}

def download_image(url, product_name):
    """Download image from URL"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        req = urllib.request.Request(url, headers=headers)
        
        print(f"   📥 Downloading from internet...")
        with urllib.request.urlopen(req, timeout=20) as response:
            image_data = response.read()
            print(f"   ✅ Downloaded {len(image_data)} bytes")
            return image_data
    except Exception as e:
        print(f"   ⚠️ Download failed: {e}")
        return None

print("=" * 60)
print("📸 DOWNLOADING REAL PRODUCT PHOTOS")
print("Developed by Elias Zananiri")
print("=" * 60)

products_updated = 0

for product in Product.objects.all():
    print(f"\n📦 Processing: {product.name}")
    
    if product.name in REAL_IMAGES:
        image_info = REAL_IMAGES[product.name]
        image_data = download_image(image_info['url'], product.name)
        
        if image_data:
            # Save the real image
            filename = f"{product.slug}_real.jpg"
            product.image.save(filename, ContentFile(image_data), save=True)
            print(f"   ✅ REAL IMAGE SAVED: {filename}")
            products_updated += 1
        else:
            print(f"   ⚠️ Using fallback for {product.name}")
    else:
        print(f"   ℹ️ No specific image for {product.name}")

print("\n" + "=" * 60)
print(f"✅ UPDATED {products_updated} products with REAL images!")
print("=" * 60)

# Show what we updated
print("\n📋 Products with REAL images:")
for product in Product.objects.all():
    if product.image:
        print(f"   ✅ {product.name} - {product.image.name}")
    else:
        print(f"   ❌ {product.name} - No image")

print("\n🔄 Restart your server and refresh the page!")
print("   python manage.py runserver")
