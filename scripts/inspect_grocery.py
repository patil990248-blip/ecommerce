import os
import sys
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
import django
django.setup()
from store.models import Grocery
from django.conf import settings

qs = Grocery.objects.filter(name__icontains='to')
if not qs.exists():
    print('No groceries found matching "to"')
else:
    for g in qs:
        print('Grocery:', g.id, g.name)
        print('  image field:', g.image)
        print('  image url:', getattr(g.image, 'url', None))
        path = os.path.join(settings.MEDIA_ROOT, g.image.name) if g.image else None
        print('  expected file path:', path)
        if path and os.path.exists(path):
            print('  file exists on disk')
        else:
            print('  file NOT found on disk')
