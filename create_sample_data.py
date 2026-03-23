"""
Sample Data Creation Script for Carbon Tracker

This script creates sample data for testing and demonstration.
Run with: python manage.py shell < create_sample_data.py

Or in the Django shell:
from tracker.models import Household, Appliance, UsageLog, EmissionFactor
from django.contrib.auth.models import User
from datetime import date, timedelta

# ... paste the content below (without the create script function)
"""

from tracker.models import Household, Appliance, UsageLog, EmissionFactor
from django.contrib.auth.models import User
from datetime import date, timedelta

# Create a test user
try:
    user = User.objects.get(username='demo')
except User.DoesNotExist:
    user = User.objects.create_user(
        username='demo',
        email='demo@carbonfree.com',
        password='demo123',
        first_name='Demo',
        last_name='User'
    )
    print(f"✅ Created user: {user.username}")

# Create household
household, created = Household.objects.get_or_create(
    user=user,
    defaults={
        'name': 'Demo Household',
        'region': 'INDIA',
        'emission_factor': 0.73
    }
)
if created:
    print(f"✅ Created household: {household.name}")
else:
    print(f"📋 Household exists: {household.name}")

# Sample appliances with realistic power ratings
appliances_data = [
    {
        'name': 'Refrigerator',
        'power_rating': 600,
        'description': 'Double-door refrigerator, energy efficient'
    },
    {
        'name': 'Washing Machine',
        'power_rating': 1500,
        'description': 'Front-load washing machine'
    },
    {
        'name': 'Air Conditioner',
        'power_rating': 2000,
        'description': '2-ton window AC unit'
    },
    {
        'name': 'Television',
        'power_rating': 100,
        'description': '32-inch LED TV'
    },
    {
        'name': 'Microwave Oven',
        'power_rating': 1000,
        'description': 'Microwave oven for cooking'
    },
    {
        'name': 'Water Heater',
        'power_rating': 2000,
        'description': 'Electric water heater'
    },
    {
        'name': 'Ceiling Fan',
        'power_rating': 75,
        'description': 'Ceiling fan for ventilation'
    },
    {
        'name': 'Laptop Charger',
        'power_rating': 90,
        'description': 'Laptop power adapter'
    },
]

created_appliances = []
for app_data in appliances_data:
    appliance, created = Appliance.objects.get_or_create(
        household=household,
        name=app_data['name'],
        defaults={
            'power_rating': app_data['power_rating'],
            'description': app_data['description']
        }
    )
    created_appliances.append(appliance)
    if created:
        print(f"✅ Created appliance: {appliance.name} ({appliance.power_rating}W)")

# Create sample usage logs for the last 30 days
print("\n📝 Creating usage logs for the last 30 days...\n")

usage_patterns = {
    'Refrigerator': 24,        # 24 hours per day
    'Television': 4,            # 4 hours per day
    'Washing Machine': (3, 3, 0, 2, 3),  # varies: 3h, 3h, 0h, 2h, 3h per week
    'Air Conditioner': 8,       # 8 hours per day
    'Microwave Oven': 0.5,      # 30 minutes per day
    'Water Heater': 2,          # 2 hours per day
    'Ceiling Fan': 12,          # 12 hours per day
    'Laptop Charger': 3,        # 3 hours per day
}

today = date.today()
log_count = 0

for i in range(30):
    log_date = today - timedelta(days=i)
    
    for appliance in created_appliances:
        pattern = usage_patterns.get(appliance.name)
        
        if pattern is None:
            continue
        
        # Vary usage based on day of week for some appliances
        if isinstance(pattern, tuple):
            # Washing machine pattern (varies by day)
            usage_hours = pattern[i % 5]  # cycle through pattern
        else:
            # Fixed daily usage with slight variation
            usage_hours = pattern
            # Add ±20% randomness for some days
            if i % 3 == 0:
                usage_hours *= 0.8
            elif i % 5 == 0:
                usage_hours *= 1.2
        
        if usage_hours > 0:
            usage_log, created = UsageLog.objects.get_or_create(
                appliance=appliance,
                household=household,
                usage_date=log_date,
                defaults={
                    'usage_hours': usage_hours
                }
            )
            if created:
                log_count += 1

print(f"✅ Created {log_count} usage logs\n")

# Create emission factors
print("🌍 Creating emission factors...\n")

emission_factors_data = {
    'US': 0.92,
    'UK': 0.48,
    'EU': 0.42,
    'INDIA': 0.73,
    'ASIA': 0.65,
}

for region, factor in emission_factors_data.items():
    EmissionFactor.objects.get_or_create(
        region=region,
        defaults={'factor': factor}
    )
    print(f"✅ Emission factor: {region} = {factor} kg CO2/kWh")

print("\n" + "="*50)
print("✨ Sample Data Created Successfully! ✨")
print("="*50)
print(f"\n📊 Summary:")
print(f"  • User: demo (password: demo123)")
print(f"  • Household: {household.name}")
print(f"  • Appliances: {len(created_appliances)}")
print(f"  • Usage Logs: {log_count}")
print(f"\n🌐 Access the app: http://127.0.0.1:8000/")
print(f"📚 Login with demo account to see sample data\n")
