# 🎯 How to Create Sample Data

The Carbon Tracker comes with a sample data generation script that creates demo users, appliances, and usage logs for testing.

## Quick Start

### Option 1: Using Django Shell (Recommended)

```bash
# 1. Open Django shell
python manage.py shell

# 2. Paste this code:
exec(open('create_sample_data.py').read())

# 3. Exit shell
exit()
```

### Option 2: Direct Execution

```bash
# Run the script directly
python manage.py shell < create_sample_data.py
```

---

## What Gets Created

### Demo User
- **Username:** `demo`
- **Password:** `demo123`
- **Email:** `demo@carbonfree.com`
- **Name:** Demo User

### Demo Household
- **Name:** Demo Household
- **Region:** India
- **Emission Factor:** 0.73 kg CO2/kWh

### 8 Sample Appliances
1. **Refrigerator** - 600W
2. **Washing Machine** - 1500W
3. **Air Conditioner** - 2000W
4. **Television** - 100W
5. **Microwave Oven** - 1000W
6. **Water Heater** - 2000W
7. **Ceiling Fan** - 75W
8. **Laptop Charger** - 90W

### 30 Days of Usage Logs
- Realistic daily patterns
- Varying usage hours
- Calculated CO2 emissions for each entry

---

## After Running the Script

### 1. Login to the Application
- Go to: http://127.0.0.1:8000/
- Click Login
- **Username:** `demo`
- **Password:** `demo123`

### 2. Explore the Dashboard
You'll see:
- ✅ Today's emissions
- ✅ Monthly emissions
- ✅ Appliance breakdown chart
- ✅ Recent usage logs

### 3. View Analytics
Click on "Analytics" to see:
- ✅ Daily emission trends (line chart)
- ✅ Appliance breakdown (pie chart)
- ✅ Detailed usage report
- ✅ Filter by date range

### 4. Check Usage Logs
Go to "Usage Logs" to see:
- ✅ 30+ logged entries
- ✅ Calculated emissions
- ✅ Edit/delete options
- ✅ Filter and pagination

---

## Sample Data Statistics

Once created, you'll have:
- **1 Demo User**
- **1 Household**
- **8 Appliances**
- **~100+ Usage Logs** (30 days × varying appliances)
- **~150+ kg CO2** total emissions (sample)

---

## Exploring the Data

### View in Django Admin
```bash
# 1. Create superuser (if not exists)
python manage.py createsuperuser

# 2. Go to admin
# http://127.0.0.1:8000/admin/

# 3. Login and explore:
# - Households
# - Appliances
# - Usage Logs
# - Emission Factors
```

### Query in Django Shell
```bash
python manage.py shell

# Get all households
from tracker.models import Household
Household.objects.all()

# Get all appliances
from tracker.models import Appliance
Appliance.objects.all()

# Get total emissions
from tracker.models import UsageLog
from django.db.models import Sum
UsageLog.objects.aggregate(total=Sum('carbon_emissions'))

# Get recent logs
UsageLog.objects.all()[:10]

exit()
```

---

## Customizing Sample Data

Edit `create_sample_data.py` to change:

### 1. Demo User Credentials
```python
user = User.objects.create_user(
    username='myuser',  # Change this
    email='my@email.com',  # Change this
    password='mypassword',  # Change this
    first_name='My',
    last_name='Name'
)
```

### 2. Household Information
```python
household, created = Household.objects.get_or_create(
    user=user,
    defaults={
        'name': 'My Home',  # Change this
        'region': 'US',  # Change to 'US', 'UK', 'EU', etc.
        'emission_factor': 0.92
    }
)
```

### 3. Appliances List
```python
appliances_data = [
    {
        'name': 'My Appliance',  # Change name
        'power_rating': 5000,  # Change watts
        'description': 'My description'  # Change description
    },
    # Add more appliances...
]
```

### 4. Usage Patterns
```python
usage_patterns = {
    'Refrigerator': 24,  # Change hours
    'Television': 4,
    # ... modify as needed
}
```

---

## Clearing Sample Data

### Option 1: Delete Everything and Reset
```bash
# Delete the database
del db.sqlite3

# Create fresh database
python manage.py migrate

# Create new sample data
python manage.py shell < create_sample_data.py
```

### Option 2: Delete via Django Admin
1. Go to http://127.0.0.1:8000/admin/
2. Delete Households (this cascades to appliances and usage logs)
3. Delete Users
4. Recreate sample data

### Option 3: Delete via Django Shell
```bash
python manage.py shell

from tracker.models import Household, Appliance, UsageLog
from django.contrib.auth.models import User

# Delete everything
UsageLog.objects.all().delete()
Appliance.objects.all().delete()
Household.objects.all().delete()
User.objects.filter(username='demo').delete()

exit()
```

---

## Troubleshooting

### Script Fails to Run
**Problem:** `exec(open('create_sample_data.py').read())` returns error

**Solution:**
```bash
# Make sure you're in the correct directory
cd carbon_tracking

# Try this instead
python manage.py shell < create_sample_data.py
```

### Data Not Appearing
**Problem:** Created data but doesn't show in app

**Solution:**
```bash
# Restart the Django server
python manage.py runserver
```

### Duplicate Data Created
**Problem:** Running script twice creates duplicates

**Solution:** The script uses `get_or_create()` which prevents duplicates. If you want to regenerate:
```bash
# Delete the database and start fresh
python manage.py migrate --run-syncdb
python manage.py shell < create_sample_data.py
```

---

## What's Inside the Script

The `create_sample_data.py` file:
1. ✅ Creates a demo user
2. ✅ Sets up a household
3. ✅ Adds 8 common appliances
4. ✅ Generates 30 days of usage logs
5. ✅ Creates emission factors
6. ✅ Prints success messages

**Total lines:** ~180 (well-commented)

---

## Next Steps After Creating Sample Data

1. **Explore Dashboard** - See your carbon footprint
2. **Add More Appliances** - Click "Add Appliance"
3. **Log New Usage** - Click "Log Usage"
4. **View Analytics** - Click "Analytics"
5. **Change Settings** - Click "Settings"
6. **Export Data** - Click "Export as CSV"

---

## Demo Data Features

### Analytics Highlights
- 30 days of realistic data
- Variable daily patterns
- Weekly variations
- Peak usage times
- Seasonal adjustments

### Educational Value
- See how carbon emissions accumulate
- Understand appliance impact
- Learn about regional differences
- Analyze trends and patterns

---

**Happy exploring! 🌿**

Use the sample data to understand the application, then:
- Register your own account
- Add your actual appliances
- Track your real carbon footprint
- Make eco-friendly decisions!

---

*Sample data is for demonstration purposes only. Your actual data will be unique to your household.*
