import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from shop.models import Color, Size, Product

colors_list = ['Noir', 'Blanc', 'Bleu', 'Rouge', 'Gris', 'Marron']
sizes_list = ['36', '37', '38', '39', '40', '41', '42', '43', '44', '45']

# Create colors
for name in colors_list:
    Color.objects.get_or_create(name=name)

# Create sizes
for name in sizes_list:
    Size.objects.get_or_create(name=name)

# Get some colors and sizes for products
noir = Color.objects.get(name='Noir')
marron = Color.objects.get(name='Marron')
bleu = Color.objects.get(name='Bleu')
s40 = Size.objects.get(name='40')
s42 = Size.objects.get(name='42')

products_data = [
    {
        'name': 'Sandale en Cuir Premium',
        'description': 'Sandales artisanales en cuir de haute qualité, confortables et élégantes pour toutes les occasions.',
        'price': 4500.00,
        'image': 'products/sandale_cuir.png',
        'colors': [marron, noir],
        'sizes': [s40, s42]
    },
    {
        'name': 'Claquette Sport Confort',
        'description': 'Claquettes légères avec semelle ergonomique, parfaites pour le sport ou la détente.',
        'price': 2500.00,
        'image': 'products/claquette_sport.png',
        'colors': [noir, bleu],
        'sizes': [s40, s42]
    },
    {
        'name': 'Tongs d\'Été Stylées',
        'description': 'Tongs colorées et résistantes, idéales pour la plage et les journées ensoleillées.',
        'price': 1800.00,
        'image': 'products/tong_ete.png',
        'colors': [bleu],
        'sizes': [s40]
    }
]

for data in products_data:
    p, created = Product.objects.get_or_create(
        name=data['name'],
        defaults={
            'description': data['description'],
            'price': data['price'],
            'image': data['image']
        }
    )
    if created:
        p.colors.set(data['colors'])
        p.sizes.set(data['sizes'])
        print(f"Created product: {p.name}")
    else:
        print(f"Product already exists: {p.name}")

print("Seeding completed successfully.")
