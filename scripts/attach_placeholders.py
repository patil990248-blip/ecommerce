#!/usr/bin/env python3
"""
Create simple SVG placeholder images for Product and Grocery items missing an image
and attach them to the ImageField so `p.image.url` points to a real file under MEDIA_ROOT/products/.

Run from project root:
    python scripts/attach_placeholders.py
"""
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
import django
django.setup()

from django.conf import settings
from django.core.files import File
from store.models import Product, Grocery


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def make_svg(text, dest_path, width=800, height=500, bg='#f3f3f3', fg='#222'):
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="{bg}" />
  <text x="50%" y="50%" font-family="Arial, Helvetica, sans-serif" font-size="32" fill="{fg}" dominant-baseline="middle" text-anchor="middle">{text}</text>
</svg>
'''
    with open(dest_path, 'w', encoding='utf-8') as f:
        f.write(svg)


def attach_placeholder(obj, filename):
    media_root = settings.MEDIA_ROOT
    products_dir = os.path.join(media_root, 'products')
    ensure_dir(products_dir)
    dest = os.path.join(products_dir, filename)
    # create svg
    make_svg(obj.name, dest)
    # attach to model
    with open(dest, 'rb') as f:
        obj.image.save(filename, File(f), save=True)


def main():
    # Products
    for p in Product.objects.all():
        if not p.image:
            filename = f'product_{p.id}.svg'
            print('Attaching placeholder for Product', p.id, p.name)
            attach_placeholder(p, filename)

    # Groceries
    for g in Grocery.objects.all():
        if not g.image:
            filename = f'grocery_{g.id}.svg'
            print('Attaching placeholder for Grocery', g.id, g.name)
            attach_placeholder(g, filename)

    print('Done')


if __name__ == '__main__':
    main()
