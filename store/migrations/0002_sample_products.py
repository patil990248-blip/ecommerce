from django.db import migrations


def create_sample_products(apps, schema_editor):
    Product = apps.get_model('Paytm', 'Product')
    Product.objects.create(name='Sample Widget', description='A sample widget', price='9.99', stock=10)
    Product.objects.create(name='Sample Gizmo', description='A sample gizmo', price='19.99', stock=5)


def reverse_sample_products(apps, schema_editor):
    Product = apps.get_model('Paytm', 'Product')
    Product.objects.filter(name__in=['Sample Widget', 'Sample Gizmo']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('Paytm', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_sample_products, reverse_sample_products),
    ]
