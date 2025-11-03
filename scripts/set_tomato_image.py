#!/usr/bin/env python3
"""
Download a tomato image and attach it to Grocery items whose name contains 'tomato' (or common misspellings).

Run from project root:
    python scripts/set_tomato_image.py
"""
import os
import sys
import urllib.request

# Ensure project root is on sys.path so 'ecommerce' settings package is importable
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
import django
django.setup()

from django.conf import settings
from django.core.files import File
from store.models import Grocery

IMG_URL = 'https://upload.wikimedia.org/wikipedia/commons/8/88/Bright_red_tomato_and_cross_section02.jpg'

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def download_image(url, dest_path):
    try:
        import ssl
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        with urllib.request.urlopen(url, context=ctx) as resp, open(dest_path, 'wb') as out:
            out.write(resp.read())
        return True
    except Exception as e:
        print('Failed to download', url, '->', e)
        return False

def main():
    media_root = getattr(settings, 'MEDIA_ROOT', None)
    if not media_root:
        print('MEDIA_ROOT is not configured in settings; aborting')
        sys.exit(1)

    products_dir = os.path.join(media_root, 'products')
    ensure_dir(products_dir)

    # Find groceries with 'tomato' or common misspellings
    qs = Grocery.objects.filter(name__iregex=r"to?m?a?t?o|tomao|toamato|tomato")
    # Fallback: any name containing 'tom'
    if not qs.exists():
        qs = Grocery.objects.filter(name__icontains='tom')

    if not qs.exists():
        print('No groceries found matching tomato/toamato/tomao')
        return

    for g in qs:
        filename = f'tomato_{g.id}.jpg'
        dest = os.path.join(products_dir, filename)
        print(f'Downloading tomato image for "{g.name}" -> {dest}')
        ok = download_image(IMG_URL, dest)
        if not ok:
            print('Download failed for', g.name)
            # Try local fallback SVG
            local_svg = os.path.join(media_root, 'products', 'tomato_4.svg')
            if os.path.exists(local_svg):
                try:
                    with open(local_svg, 'rb') as f:
                        django_file = File(f)
                        g.image.save(filename, django_file, save=True)
                    print('Attached local SVG for', g.name)
                except Exception as e:
                    print('Failed to attach local SVG for', g.name, e)
            else:
                continue
        # Attach to the ImageField
        try:
            with open(dest, 'rb') as f:
                django_file = File(f)
                g.image.save(filename, django_file, save=True)
            print('Updated', g.name, 'image to', g.image.url)
        except Exception as e:
            print('Failed to attach image for', g.name, e)

if __name__ == '__main__':
    main()
