from decimal import Decimal
from django.core.management.base import BaseCommand
from rides.models import RideCategory


class Command(BaseCommand):
    help = "Seed simple Polo ride categories."

    def handle(self, *args, **kwargs):
        categories_data = [
            {
                'name': 'Polo Mini',
                'slug': 'polo-mini',
                'vehicle_type': 'Hatchback',
                'subtitle': 'Affordable everyday AC hatchbacks',
                'description': 'Compact, comfortable, and budget-friendly rides for daily city commutes.',
                'capacity': 4,
                'base_fare': Decimal('50.00'),
                'per_km_rate': Decimal('12.00'),
                'icon_name': 'car',
            },
            {
                'name': 'Polo Sedan',
                'slug': 'polo-sedan',
                'vehicle_type': 'Sedan',
                'subtitle': 'Spacious sedans with top-rated drivers',
                'description': 'Enjoy extra legroom, smooth ride comfort, and large luggage space for work or leisure.',
                'capacity': 4,
                'base_fare': Decimal('80.00'),
                'per_km_rate': Decimal('16.00'),
                'icon_name': 'car-side',
            },
            {
                'name': 'Polo SUV',
                'slug': 'polo-suv',
                'vehicle_type': 'SUV (6-Seater)',
                'subtitle': 'Spacious 6-seater cars for family & trips',
                'description': 'Plenty of room for groups, luggage, airport transfers, and family travel.',
                'capacity': 6,
                'base_fare': Decimal('120.00'),
                'per_km_rate': Decimal('22.00'),
                'icon_name': 'truck',
            },
            {
                'name': 'Polo Auto',
                'slug': 'polo-auto',
                'vehicle_type': 'Auto Rickshaw',
                'subtitle': 'Metered 3-wheeler rides at your doorstep',
                'description': 'Quick, pocket-friendly rides without the hassle of street bargaining.',
                'capacity': 3,
                'base_fare': Decimal('30.00'),
                'per_km_rate': Decimal('10.00'),
                'icon_name': 'shuttle-van',
            },
            {
                'name': 'Polo Bike',
                'slug': 'polo-bike',
                'vehicle_type': 'Motorcycle / Scooter',
                'subtitle': 'Fastest way to beat city traffic solo',
                'description': 'Quick solo travel through peak city traffic at the lowest price.',
                'capacity': 1,
                'base_fare': Decimal('20.00'),
                'per_km_rate': Decimal('7.00'),
                'icon_name': 'motorcycle',
            },
        ]

        # Clear old and seed new
        RideCategory.objects.all().delete()
        for data in categories_data:
            RideCategory.objects.create(**data)
            self.stdout.write(self.style.SUCCESS(f"Created Polo category: {data['name']}"))

        self.stdout.write(self.style.SUCCESS("Polo ride categories ready."))
