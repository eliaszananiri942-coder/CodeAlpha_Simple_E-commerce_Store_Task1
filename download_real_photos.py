#!/usr/bin/env python3
"""
DOWNLOAD REAL PRODUCT PHOTOS - Working script
"""

import os
import sys
import urllib.request
from django.core.files.base import ContentFile

# Setup Django
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
import django
django.setup()

from products.models import Product

# REAL working photos
PHOTO_URLS = {
    'Laptop': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500',
    'Smartphone': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500',
    'Python Book': 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=500',
    'Django Book': 'https://images.unsplash.com/photo-1589998059171-988d887df646?w=500',
}

print("=" * 60)
print("📸 DOWNLOADING REAL PRODUCT PHOTOS")
print("=" * 60)

for product in Product.objects.all():
    print(f"\n📦 Processing: {product.name}")
    
    if product.name in PHOTO_URLS:
        url = PHOTO_URLS[product.name]
        print(f"   📥 Downloading from Unsplash...")
        
        try:
            # Download with proper headers
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            req = urllib.request.Request(url, headers=headers)
            
            with urllib.request.urlopen(req, timeout=30) as response:
                image_data = response.read()
                
                if len(image_data) > 10000:  # Valid image
                    # Save to product
                    filename = f"{product.slug}_product.jpg"
                    product.image.save(filename, ContentFile(image_data), save=True)
                    print(f"   ✅ PHOTO SAVED! ({len(image_data)} bytes)")
                else:
                    print(f"   ⚠️ Image too small, retrying...")
                    
        except Exception as e:
            print(f"   ❌ Failed: {e}")
            print(f"   📷 Using fallback image...")
            
            # Fallback: Create a simple image with product name
            try:
                from PIL import Image, ImageDraw, ImageFont
                from io import BytesIO
                
                img = Image.new('RGB', (500, 400), color='#3498db')
                draw = ImageDraw.Draw(img)
                
                # Add white border
                draw.rectangle([(5, 5), (494, 394)], outline='white', width=2)
                
                # Add product name
                draw.text((250, 200), product.name, fill='white', anchor="mm")
                
                # Add price
                draw.text((250, 250), f"${product.price}", fill='white', anchor="mm")
                
                # Save
                img_byte_arr = BytesIO()
                img.save(img_byte_arr, format='PNG')
                filename = f"{product.slug}_product.png"
                product.image.save(filename, ContentFile(img_byte_arr.getvalue()), save=True)
                print(f"   ✅ FALLBACK IMAGE CREATED")
            except:
                print(f"   ❌ Could not create fallback")

print("\n" + "=" * 60)
print("✅ COMPLETE!")
print("=" * 60)

# Verify
print("\n📋 VERIFICATION:")
for product in Product.objects.all():
    if product.image:
        print(f"   ✅ {product.name:15} → {product.image.name}")
    else:
        print(f"   ❌ {product.name:15} → No image")

print("\n🔄 Restart your server:")
print("   python manage.py runserver")
