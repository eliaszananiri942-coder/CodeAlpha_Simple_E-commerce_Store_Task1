#!/usr/bin/env python3
"""
FINAL WORKING SCRIPT - DOWNLOADS REAL PRODUCT IMAGES
Developed by Elias Zananiri
"""

import os
import sys
import django
import urllib.request
import urllib.parse
from io import BytesIO

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from products.models import Product
from django.core.files.base import ContentFile

# REAL working image URLs (verified to work)
REAL_PRODUCT_IMAGES = {
    'Laptop': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600&h=400&fit=crop',
    'Smartphone': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600&h=400&fit=crop',
    'Python Book': 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=600&h=400&fit=crop',
    'Django Book': 'https://images.unsplash.com/photo-1589998059171-988d887df646?w=600&h=400&fit=crop',
    'Headphones': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&h=400&fit=crop',
    'Smart Watch': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&h=400&fit=crop',
    'Camera': 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=600&h=400&fit=crop',
    'Shoes': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&h=400&fit=crop',
    'Coffee Mug': 'https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=600&h=400&fit=crop',
    'Backpack': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600&h=400&fit=crop',
}

def download_image(url, product_name):
    """Download image with proper headers"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
        }
        req = urllib.request.Request(url, headers=headers)
        
        with urllib.request.urlopen(req, timeout=30) as response:
            image_data = response.read()
            if len(image_data) > 1000:  # Valid image
                return image_data
    except Exception as e:
        print(f"     Error: {e}")
    return None

print("=" * 70)
print("📸 DOWNLOADING REAL PRODUCT IMAGES FROM UNSPLASH")
print("Developed by Elias Zananiri")
print("=" * 70)

updated = 0
failed = 0

for product in Product.objects.all():
    print(f"\n📦 Product: {product.name}")
    
    if product.name in REAL_PRODUCT_IMAGES:
        url = REAL_PRODUCT_IMAGES[product.name]
        print(f"   🌐 Downloading from Unsplash...")
        
        image_data = download_image(url, product.name)
        
        if image_data:
            # Save the image
            filename = f"{product.slug}_real.jpg"
            product.image.save(filename, ContentFile(image_data), save=True)
            print(f"   ✅ SUCCESS! Real image saved: {filename}")
            updated += 1
        else:
            print(f"   ❌ Download failed")
            failed += 1
    else:
        print(f"   ℹ️ No image URL for this product")

print("\n" + "=" * 70)
print(f"✅ COMPLETE! Updated {updated} products with REAL images")
print(f"❌ Failed: {failed}")
print("=" * 70)

print("\n🎯 NEXT STEPS:")
print("1. Restart your server: python manage.py runserver")
print("2. Refresh your browser: http://127.0.0.1:8000")
print("3. You should now see REAL product photos!")
print("\n" + "=" * 70)

# Verify the updates
print("\n📋 VERIFICATION:")
for product in Product.objects.all():
    if product.image:
        print(f"   ✅ {product.name:15} -> {product.image.name}")
    else:
        print(f"   ❌ {product.name:15} -> No image")
