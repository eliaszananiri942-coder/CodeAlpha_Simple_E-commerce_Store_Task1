#!/usr/bin/env python3
"""
USE SYMBOLS/ICONS FOR PYTHON AND DJANGO
"""

import os
import django
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from products.models import Product

def create_symbol_image(symbol, text, color, bg_color='white'):
    """Create a symbol-based image"""
    img = Image.new('RGB', (400, 400), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Draw border
    draw.rectangle([(10, 10), (390, 390)], outline=color, width=3)
    
    # Draw symbol (using text as emoji)
    try:
        # Try to use a larger font for emoji
        draw.text((200, 180), symbol, fill=color, size=80, anchor="mm")
        draw.text((200, 270), text, fill=color, size=30, anchor="mm")
    except:
        draw.text((200, 200), symbol, fill=color)
    
    # Save
    img_byte_arr = BytesIO()
    img.save(img_byte_arr, format='PNG')
    return img_byte_arr.getvalue()

print("=" * 60)
print("CREATING SYMBOL IMAGES")
print("=" * 60)

for product in Product.objects.all():
    print(f"\n📦 {product.name}")
    
    if 'Python' in product.name:
        image_data = create_symbol_image('🐍', 'Python', '#3776AB')
        product.image.save('python_symbol.png', ContentFile(image_data), save=True)
        print(f"   ✅ Python symbol image created")
        
    elif 'Django' in product.name:
        image_data = create_symbol_image('🌿', 'Django', '#092E20')
        product.image.save('django_symbol.png', ContentFile(image_data), save=True)
        print(f"   ✅ Django symbol image created")
        
    elif 'Laptop' in product.name:
        image_data = create_symbol_image('💻', 'Laptop', '#2c3e50')
        product.image.save('laptop_symbol.png', ContentFile(image_data), save=True)
        print(f"   ✅ Laptop symbol image created")
        
    elif 'Smartphone' in product.name:
        image_data = create_symbol_image('📱', 'Smartphone', '#2c3e50')
        product.image.save('phone_symbol.png', ContentFile(image_data), save=True)
        print(f"   ✅ Smartphone symbol image created")

print("\n" + "=" * 60)
print("✅ ALL PRODUCTS HAVE SYMBOL IMAGES")
print("=" * 60)
print("\n🎯 Now each product has its own unique symbol:")
print("   🐍 Python Book - Python snake symbol")
print("   🌿 Django Book - Django green symbol")
print("   💻 Laptop - Computer symbol")
print("   📱 Smartphone - Phone symbol")
