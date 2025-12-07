from django.core.management.base import BaseCommand
from cities.models import City


class Command(BaseCommand):
    help = 'Seed the database with initial favourite cities'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing cities before seeding',
        )

    def handle(self, *args, **options):
        cities_data = [
            {'name': 'Amsterdam', 'country': 'Netherlands'},
            {'name': 'Paris', 'country': 'France'},
            {'name': 'London', 'country': 'United Kingdom'},
            {'name': 'Berlin', 'country': 'Germany'},
            {'name': 'Rome', 'country': 'Italy'},
            {'name': 'Madrid', 'country': 'Spain'},
            {'name': 'Vienna', 'country': 'Austria'},
            {'name': 'Prague', 'country': 'Czech Republic'},
            {'name': 'Barcelona', 'country': 'Spain'},
            {'name': 'Budapest', 'country': 'Hungary'},
        ]

        if options['clear']:
            self.stdout.write(self.style.WARNING('Clearing existing cities...'))
            City.objects.all().delete()
            self.stdout.write(self.style.SUCCESS('All cities deleted.'))

        created_count = 0
        skipped_count = 0

        for city_data in cities_data:
            city, created = City.objects.get_or_create(
                name=city_data['name'],
                country=city_data['country'],
                defaults=city_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created: {city.name}, {city.country}')
                )
            else:
                skipped_count += 1
                self.stdout.write(
                    self.style.WARNING(f'⊘ Skipped (already exists): {city.name}, {city.country}')
                )

        self.stdout.write(self.style.SUCCESS(
            f'\nSeeding complete! Created {created_count} cities, skipped {skipped_count} existing cities.'
        ))

