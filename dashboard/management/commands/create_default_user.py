from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from dashboard.models import Appliance

class Command(BaseCommand):
    help = 'Create default user VIK with password VB1234 and sample critical appliances'

    def handle(self, *args, **options):
        # Create default user
        if not User.objects.filter(username='VIK').exists():
            User.objects.create_user(username='VIK', password='VB1234')
            self.stdout.write(self.style.SUCCESS('Successfully created user VIK'))

        # Create sample critical appliances
        critical_appliances = [
            {'name': 'Air Conditioner', 'power_rating': 1500, 'threshold_hours': 8, 'is_critical': True, 'priority_level': 3},
            {'name': 'Refrigerator', 'power_rating': 200, 'threshold_hours': 24, 'is_critical': True, 'priority_level': 2},
            {'name': 'Water Heater', 'power_rating': 3000, 'threshold_hours': 4, 'is_critical': True, 'priority_level': 3},
            {'name': 'Washing Machine', 'power_rating': 800, 'threshold_hours': 2, 'is_critical': False, 'priority_level': 1},
            {'name': 'Microwave', 'power_rating': 1200, 'threshold_hours': 1, 'is_critical': False, 'priority_level': 1},
        ]

        for appliance_data in critical_appliances:
            appliance, created = Appliance.objects.get_or_create(
                name=appliance_data['name'],
                defaults=appliance_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created appliance: {appliance.name}'))
            else:
                # Update existing appliance with new fields
                appliance.power_rating = appliance_data['power_rating']
                appliance.threshold_hours = appliance_data['threshold_hours']
                appliance.is_critical = appliance_data['is_critical']
                appliance.priority_level = appliance_data['priority_level']
                appliance.save()
                self.stdout.write(self.style.SUCCESS(f'Updated appliance: {appliance.name}'))