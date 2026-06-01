#!/usr/bin/env python3
"""
ADD PHOTOS TO EXISTING PRODUCTS
Developed by Elias Zananiri
"""

import os
import sys
import django
from django.core.files.base import ContentFile
from io import BytesIO

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from products.models import Product

# Try to import PIL for image creation
try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("⚠️  Installing Pillow...")
    os.system("pip install Pillow")
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True

def create_product_image(product_name, size=(400, 400)):
    """Create a beautiful product image with gradient and product name"""
    
    # Create gradient background
    img = Image.new('RGB', size)
    draw = ImageDraw.Draw(img)
    
    # Draw gradient (top to bottom)
    for i in range(size[1]):
        r = int(52 + (41 - 52) * i / size[1])
        g = int(152 + (128 - 152) * i / size[1])
        b = int(219 + (185 - 219) * i / size[1])
        draw.line([(0, i), (size[0], i)], fill=(r, g, b))
    
    # Draw border
    draw.rectangle([(5, 5), (size[0]-5, size[1]-5)], outline=(255,255,255), width=2)
    
    # Draw a decorative circle
    draw.ellipse([(size[0]//2 - 50, size[1]//2 - 50), 
                  (size[0]//2 + 50, size[1]//2 + 50)], 
                  outline=(255,255,255), width=2)
    
    # Add shopping cart icon symbol
    draw.text((size[0]//2 - 15, size[1]//2 - 15), "🛒", fill=(255,255,255), size=30)
    
    # Add product name
    try:
        # Try to use a font, fall back to default if not available
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Wrap text if too long
    max_chars = 25
    if len(product_name) > max_chars:
        product_name = product_name[:max_chars-3] + "..."
    
    # Get text size and position
    bbox = draw.textbbox((0, 0), product_name, font=font)
    text_width = bbox[2] - bbox[0]
    text_x = (size[0] - text_width) // 2
    text_y = size[1] - 50
    
    # Add text background
    draw.rectangle([(text_x - 5, text_y - 5), 
                    (text_x + text_width + 5, text_y + 25)], 
                    fill=(0,0,0,128))
    draw.text((text_x, text_y), product_name, fill=(255,255,255), font=font)
    
    # Save to bytes
    img_byte_arr = BytesIO()
    img.save(img_byte_arr, format='PNG')
    return img_byte_arr.getvalue()

print("=" * 60)
print("📸 ADDING PHOTOS TO PRODUCTS")
print("Developed by Elias Zananiri")
print("=" * 60)

# Count products
products = Product.objects.all()
total_products = products.count()
print(f"\n📦 Found {total_products} products in database\n")

updated_count = 0
for product in products:
    print(f"🔧 Processing: {product.name}")
    
    # Check if product already has an image
    if product.image and product.image.name and product.image.name != '':
        print(f"   ✅ Already has image: {product.image.name}")
        continue
    
    # Create image for product
    try:
        image_data = create_product_image(product.name)
        filename = f"{product.slug}_product.png"
        
        # Save to product
        product.image.save(filename, ContentFile(image_data), save=True)
        print(f"   ✅ Added photo: {filename}")
        updated_count += 1
    except Exception as e:
        print(f"   ❌ Error: {e}")

print("\n" + "=" * 60)
print(f"✅ COMPLETE! Added photos to {updated_count}/{total_products} products")
print("=" * 60)

# Show final results
print("\n📋 Updated Products:")
for product in products:
    status = "✅" if product.image else "❌"
    print(f"   {status} {product.name}")

print("\n💡 To view your products with photos:")
print("   1. Start server: python manage.py runserver")
print("   2. Visit: http://127.0.0.1:8000")
print("=" * 60)
