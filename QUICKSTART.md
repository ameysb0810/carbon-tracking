# 🚀 Quick Start Guide - Carbon Tracker

## One-Minute Setup

### Step 1: Verify Installation
Ensure Python is installed:
```bash
python --version
```

### Step 2: Install Dependencies (if not done)
```bash
pip install django
```

### Step 3: Run the Server
From the `carbon_tracking` folder:
```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

### Step 4: Open in Browser
Visit: **http://127.0.0.1:8000/**

---

## Creating Your First Account

1. **Click "Sign up"** on the login page
2. **Enter details:**
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: Choose a strong password
3. **Complete registration** - You'll be auto-logged in
4. **Setup household:**
   - Name: "My Home" (or your preference)
   - Region: "India" (or your region)
5. **Click "Complete Setup"**

---

## Getting Started with the App

### ✅ Step 1: Add Your Appliances
1. Go to **Appliances** → **Add Appliance**
2. Enter details:
   - **Appliance Name:** Washing Machine
   - **Power Rating:** 1500 (watts)
   - **Description:** Front-load, energy-efficient (optional)
3. Click **Add Appliance**

Add a few more common appliances:
- Refrigerator: 600W
- TV: 100W
- Air Conditioner: 1500W
- Microwave: 1000W

### ✅ Step 2: Log Your Usage
1. Go to **Usage Logs** → **Log Usage**
2. Enter:
   - **Appliance:** Washing Machine
   - **Date:** Today's date
   - **Usage Hours:** 2.5 (2 hours 30 minutes)
3. Click **Log Usage**

The app will automatically calculate:
```
Power: 1.5 kW
Hours: 2.5
Emission Factor: 0.73 kg CO2/kWh (for India)
Carbon Emissions: 1.5 × 2.5 × 0.73 = 2.74 kg CO2
```

Add more logs for different appliances and dates.

### ✅ Step 3: View Your Dashboard
Click **Dashboard** to see:
- Today's emissions
- Monthly emissions
- Appliance breakdown chart
- Recent usage logs

### ✅ Step 4: Explore Analytics
Go to **Analytics** to see:
- Daily emission trends (chart)
- Emissions by appliance (pie chart)
- Filter by date range
- Download detailed report

### ✅ Step 5: Change Settings
Go to **Settings** to:
- Change your household name
- Switch regions (affects emission calculations)
- Download all your data as CSV

---

## Features at a Glance

| Feature | Where to Find |
|---------|---------------|
| 📊 Dashboard | Home page (click "Dashboard") |
| 🔌 Add Appliance | Appliances → Add Appliance |
| 📝 Log Usage | Usage Logs → Log Usage |
| 📈 Analytics | Click "Analytics" in navbar |
| ⚙️ Settings | Click "Settings" in navbar |
| 💾 Export Data | Settings → Export as CSV |
| 🚪 Logout | Click "Logout" in navbar |

---

## Tips & Tricks

### 💡 Finding Power Ratings
- Check the appliance's manual or specification sheet
- Look on a sticker/label on the appliance
- Search online: "[appliance model] power consumption"

### 📅 Logging Past Usage
Use the date selector to log usage from previous days:
- Monday: 2 hours
- Tuesday: 1.5 hours
- Wednesday: 3 hours

The app will calculate total emissions automatically!

### 📊 Analyzing Patterns
Use the Analytics page with date filters to see:
- Which appliances use the most power
- Your daily/weekly/monthly trends
- When you used the most energy

### 🌍 Changing Regions
If you move to a different country:
1. Go to Settings
2. Change Region
3. All future calculations use the new emission factor
4. Historical data remains unchanged

---

## Test Account

Want to explore without registering? Use the admin panel:

```bash
python manage.py createsuperuser
```

Then visit: http://127.0.0.1:8000/admin/

---

## Common Issues

### Server Not Starting?
Make sure you're in the correct directory:
```bash
cd carbon_tracking
python manage.py runserver
```

### Port Already in Use?
Use a different port:
```bash
python manage.py runserver 8001
```

### Database Issues?
Reset the database:
```bash
python manage.py migrate --run-syncdb
```

---

## 📞 Need Help?

- Check the **README.md** for detailed documentation
- Hover over icons in the app for tooltips
- Each form has helpful hints below the inputs

---

**Happy tracking! 🌱**

Start monitoring your household's carbon footprint today and make eco-friendly decisions!
