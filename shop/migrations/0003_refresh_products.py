from django.db import migrations


def refresh_products(apps, schema_editor):
    Product = apps.get_model('shop', 'Product')
    updates = {
        'neon-berry': {'stock': 105, 'taste': 'Клубника + малина', 'title': 'NEON BERRY'},
        'citrus-punch': {'stock': 64, 'taste': 'Цитрус + лайм', 'title': 'CITRUS PUNCH'},
        'arctic-mint': {'stock': 92, 'taste': 'Ледяная мята + лимон', 'title': 'ARCTIC MINT'},
        'mango-storm': {'stock': 47, 'taste': 'Манго + маракуйя', 'title': 'MANGO STORM'},
    }

    for slug, defaults in updates.items():
        Product.objects.filter(slug=slug).update(**defaults)


class Migration(migrations.Migration):

    dependencies = [
        ('shop', '0002_seed_products'),
    ]

    operations = [
        migrations.RunPython(refresh_products, migrations.RunPython.noop),
    ]
