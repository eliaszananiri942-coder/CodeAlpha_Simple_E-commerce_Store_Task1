#!/usr/bin/env python3
import os
import sys

sys.path.insert(0, os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')

import django
django.setup()

from products.models import Product
from django.core.files import File

# First, let's see what products we have
print("=" * 60)
print("📦 PRODUCTS IN DATABASE:")
print("=" * 60)
products = Product.objects.all()
for p in products:
    print(f"   - {p.name}")

print("\n" + "=" * 60)
print("📸 ASSIGNING REAL PHOTOS")
print("=" * 60)

# Map common product name variations to images
image_files = {
    'laptop_product.jpg': ['Laptop', 'Laptop Computer', 'laptop'],
    'smartphone_product.jpg': ['Smartphone', 'Phone', 'Mobile Phone', 'smartphone'],
    'python_book_product.jpg': ['Python Book', 'Python', 'Learn Python', 'python'],
    'django_book_product.jpg': ['Django Book', 'Django', 'django'],
}

# Also download missing images
import urllib.request
download_urls = {
    'laptop_product.jpg': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500',
    'smartphone_product.jpg': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500',
    'python_book_product.jpg': 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=500',
    'django_book_product.jpg': 'https://images.unsplash.com/photo-1589998059171-988d887df646?w=500',
}

# Ensure all images exist locally
for filename, url in download_urls.items():
    filepath = f'media/products/{filename}'
    if not os.path.exists(filepath) or os.path.getsize(filepath) < 1000:
        print(f"📥 Downloading {filename}...")
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=15) as response:
                image_data = response.read()
                with open(filepath, 'wb') as f:
                    f.write(image_data)
                print(f"   ✅ Downloaded {filename} ({len(image_data)} bytes)")
        except Exception as e:
            print(f"   ❌ Failed: {e}")

# Assign photos to products
assigned = 0
for product in Product.objects.all():
    print(f"\n📦 Product: {product.name}")
    
    # Find matching image
    image_found = None
    for filename, names in image_files.items():
        if product.name in names or any(name.lower() in product.name.lower() for name in names):
            image_found = filename
            break
    
    # Also check by partial match
    if not image_found:
        if 'laptop' in product.name.lower():
            image_found = 'laptop_product.jpg'
        elif 'smart' in product.name.lower() or 'phone' in product.name.lower():
            image_found = 'smartphone_product.jpg'
        elif 'python' in product.name.lower():
            image_found = 'python_book_product.jpg'
        elif 'django' in product.name.lower():
            image_found = 'django_book_product.jpg'
    
    if image_found:
        filepath = f'media/products/{image_found}'
        if os.path.exists(filepath) and os.path.getsize(filepath) > 1000:
            with open(filepath, 'rb') as f:
                product.image.save(image_found, File(f), save=True)
                print(f"   ✅ PHOTO ASSIGNED: {image_found}")
                assigned += 1
        else:
            print(f"   ❌ Image file missing: {filepath}")
    else:
        print(f"   ⚠️ No matching image found for '{product.name}'")

print("\n" + "=" * 60)
print(f"✅ COMPLETE! Assigned {assigned} out of {products.count()} products")
print("=" * 60)

print("\n📋 FINAL VERIFICATION:")
for product in Product.objects.all():
    if product.image:
        print(f"   ✅ {product.name}: {product.image.name}")
    else:
        print(f"   ❌ {product.name}: No photo")

print("\n🔄 RESTART YOUR SERVER:")
print("   ./venv/bin/python manage.py runserver")
