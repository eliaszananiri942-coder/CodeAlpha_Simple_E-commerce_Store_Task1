#!/usr/bin/env python3
"""
EXACT PRODUCT IMAGES - One specific image per product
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

# EXACT images for each specific product
EXACT_IMAGES = {
    'Laptop': {
        'url': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500',
        'description': 'Silver laptop on white desk'
    },
    'Smartphone': {
        'url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500',
        'description': 'Black smartphone showing screen'
    },
    'Python Book': {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/c/c3/Python-logo-notext.svg?w=500',
        'description': 'Python programming language logo'
    },
    'Django Book': {
        'url': 'https://static.djangoproject.com/img/logos/django-logo-positive.png?w=500',
        'description': 'Django framework logo'
    },
    'Headphones': {
        'url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500',
        'description': 'White headphones'
    }
}

print("=" * 70)
print("📸 SETTING EXACT IMAGES FOR EACH PRODUCT")
print("Developed by Elias Zananiri")
print("=" * 70)

updated = 0

for product in Product.objects.all():
    print(f"\n📦 Product: {product.name}")
    
    if product.name in EXACT_IMAGES:
        image_info = EXACT_IMAGES[product.name]
        url = image_info['url']
        
        print(f"   🖼️  Getting: {image_info['description']}")
        
        try:
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
            req = urllib.request.Request(url, headers=headers)
            
            with urllib.request.urlopen(req, timeout=15) as response:
                image_data = response.read()
                
                # Determine file extension
                if 'svg' in url:
                    filename = f"{product.slug}_logo.svg"
                else:
                    filename = f"{product.slug}_product.jpg"
                
                product.image.save(filename, ContentFile(image_data), save=True)
                print(f"   ✅ EXACT IMAGE SAVED: {filename}")
                updated += 1
                
        except Exception as e:
            print(f"   ❌ Failed: {e}")
            print(f"   🎨 Creating custom image for {product.name}")
            
            # Create a custom image with PIL
            from PIL import Image, ImageDraw, ImageFont
            from io import BytesIO
            
            img = Image.new('RGB', (500, 500), color='white')
            draw = ImageDraw.Draw(img)
            
            # Draw border
            draw.rectangle([(10, 10), (490, 490)], outline='#3498db', width=3)
            
            # Draw product specific icon
            if product.name == 'Python Book':
                draw.text((250, 200), "🐍", fill='#3776AB', size=100, anchor="mm")
                draw.text((250, 280), "Python", fill='#3776AB', size=40, anchor="mm")
            elif product.name == 'Django Book':
                draw.text((250, 200), "🌿", fill='#092E20', size=100, anchor="mm")
                draw.text((250, 280), "Django", fill='#092E20', size=40, anchor="mm")
            elif product.name == 'Laptop':
                draw.text((250, 200), "💻", fill='#2c3e50', size=100, anchor="mm")
                draw.text((250, 280), "Laptop", fill='#2c3e50', size=40, anchor="mm")
            elif product.name == 'Smartphone':
                draw.text((250, 200), "📱", fill='#2c3e50', size=100, anchor="mm")
                draw.text((250, 280), "Phone", fill='#2c3e50', size=40, anchor="mm")
            else:
                draw.text((250, 200), "🛒", fill='#3498db', size=100, anchor="mm")
                draw.text((250, 280), product.name, fill='#3498db', size=30, anchor="mm")
            
            # Save image
            img_byte_arr = BytesIO()
            img.save(img_byte_arr, format='PNG')
            filename = f"{product.slug}_custom.png"
            product.image.save(filename, ContentFile(img_byte_arr.getvalue()), save=True)
            print(f"   ✅ Custom image created")
            
    else:
        print(f"   ℹ️ No specific image needed")

print("\n" + "=" * 70)
print(f"✅ COMPLETE! Updated {updated} products with EXACT images")
print("=" * 70)

# Verification
print("\n📋 FINAL PRODUCT IMAGES:")
for product in Product.objects.all():
    if product.image:
        print(f"   {product.name:15} → {product.image.name}")
    else:
        print(f"   {product.name:15} → No image")

print("\n🎯 RESTART YOUR SERVER AND REFRESH:")
print("   python manage.py runserver")
print("   http://127.0.0.1:8000/")
