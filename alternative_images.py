#!/usr/bin/env python3
"""
ALTERNATIVE IMAGE SOURCES - PEXELS AND PLACEHOLDER IMAGES
"""

import os
import django
import urllib.request
from django.core.files.base import ContentFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from products.models import Product

# Alternative working image URLs
ALT_IMAGES = {
    'Laptop': 'https://picsum.photos/id/0/600/400',  # Laptop from Lorem Picsum
    'Smartphone': 'https://picsum.photos/id/1/600/400',  # Phone
    'Python Book': 'https://picsum.photos/id/20/600/400',  # Book
    'Django Book': 'https://picsum.photos/id/21/600/400',  # Another book
    'Headphones': 'https://picsum.photos/id/26/600/400',  # Headphones
    'Camera': 'https://picsum.photos/id/10/600/400',  # Camera
    'Shoes': 'https://picsum.photos/id/96/600/400',  # Shoes
}

print("=" * 60)
print("DOWNLOADING ALTERNATIVE IMAGES")
print("=" * 60)

for product in Product.objects.all():
    if product.name in ALT_IMAGES:
        url = ALT_IMAGES[product.name]
        print(f"\n📥 Downloading for {product.name}...")
        
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as response:
                image_data = response.read()
                filename = f"{product.slug}_alt.jpg"
                product.image.save(filename, ContentFile(image_data), save=True)
                print(f"   ✅ Saved!")
        except Exception as e:
            print(f"   ❌ Failed: {e}")

print("\n✅ Complete!")
