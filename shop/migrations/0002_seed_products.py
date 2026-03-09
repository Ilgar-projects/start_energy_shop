from django.db import migrations


def seed_products(apps, schema_editor):
    Product = apps.get_model('shop', 'Product')
    products = [
        {
            'slug': 'neon-berry',
            'title': 'NEON BERRY',
            'taste': 'Клубника + малина',
            'stock': 105,
            'tagline': 'клубника + малина',
            'can_theme': 'pink',
            'accent_text': 'розовый взрыв',
        },
        {
            'slug': 'citrus-punch',
            'title': 'CITRUS PUNCH',
            'taste': 'Цитрус + лайм',
            'stock': 64,
            'tagline': 'цитрус + лайм',
            'can_theme': 'gold',
            'accent_text': 'удар цитруса',
        },
        {
            'slug': 'arctic-mint',
            'title': 'ARCTIC MINT',
            'taste': 'Ледяная мята + лимон',
            'stock': 82,
            'tagline': 'ледяная мята + лимон',
            'can_theme': 'cyan',
            'accent_text': 'морозный заряд',
        },
        {
            'slug': 'mango-storm',
            'title': 'MANGO STORM',
            'taste': 'Манго + маракуйя',
            'stock': 47,
            'tagline': 'манго + маракуйя',
            'can_theme': 'orange',
            'accent_text': 'тропический шторм',
        },
    ]

    for item in products:
        Product.objects.update_or_create(slug=item['slug'], defaults=item)


def unseed_products(apps, schema_editor):
    Product = apps.get_model('shop', 'Product')
    Product.objects.filter(slug__in=['neon-berry', 'citrus-punch', 'arctic-mint', 'mango-storm']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('shop', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_products, unseed_products),
    ]
