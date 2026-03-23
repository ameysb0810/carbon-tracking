# 🌿 CARBON TRACKER - VISUAL GUIDE

## 🎯 Application Overview

```
┌─────────────────────────────────────────────────────────────┐
│                 CARBON TRACKER APPLICATION                  │
│                   (Localhost:8000)                          │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
    NOT LOGGED IN        LOGGED IN          LOGGED IN
        │                   │                   │
    ┌───────┐           ┌─────────┐       ┌──────────┐
    │ Login │           │Dashboard│       │ Analytics│
    └───────┘           └─────────┘       └──────────┘
        │                   │                   │
        │          ┌────────┼────────┐         │
        │          │        │        │         │
        │      ┌────────┐  ┌──────┐ ┌──────┐  │
        │      │Devices │  │Usage │ │Export│  │
        │      └────────┘  └──────┘ └──────┘  │
        │          │        │        │         │
        └──────────┴────────┴────────┴─────────┘
                         │
                    DATABASE
                   (SQLite3)
                         │
        ┌────────────────┼────────────────┐
        │                │                │
    ┌───────────┐   ┌─────────┐   ┌──────────┐
    │  Household│   │Appliance │   │ UsageLog │
    └───────────┘   └─────────┘   └──────────┘
```

---

## 📱 Page Flow Diagram

```
START
  │
  ├─→ [Login Page] ←─────────────────┐
  │      │                           │
  │      │ New User? ↓               │
  │      └─→ [Register Page] ───────┐
  │           │                     │
  │           │ Create Account      │
  │           ↓                     │
  │      [Household Setup] ←────────┘
  │           │
  │           │ Setup Household
  │           ↓
  │      [DASHBOARD] ←──────────────────────┐
  │           │                            │
  │      ┌────┼────┬─────────┬───────────┐ │
  │      │    │    │         │           │ │
  │      ↓    ↓    ↓         ↓           ↓ │
  │   [Add]  [View] [Log]   [View]  [Export]
  │  Device  Device Usage Analytics  Data
  │      │    │    │         │           │
  │      └────┴────┴─────────┴───────────┘
  │           │
  │      [Settings] ◄──────────────────────┐
  │           │                           │
  │      Change Region  ──────────────────┘
  │           │
  │      [Logout]
  │           │
  └─→ Back to Login

```

---

## 🗂️ User Experience Journey

### Registration Flow
```
User visits localhost:8000
         ↓
   Redirected to Login
         ↓
   Clicks "Sign up"
         ↓
   Enters registration details
   - Username
   - Email
   - Password
         ↓
   Form validated ✓
         ↓
   Account created
   Household auto-created
         ↓
   Auto-logged in
         ↓
   Household setup page
         ↓
   Enter household name & region
         ↓
   Dashboard loaded with empty state
         ↓
   Ready to start tracking!
```

### Daily Usage Flow
```
1. Login
   ↓
2. Dashboard
   (See today's emissions)
   ↓
3. Click "Log Usage"
   ↓
4. Select appliance
   ↓
5. Select date
   ↓
6. Enter hours
   ↓
7. Click "Log Usage"
   ↓
8. CO2 auto-calculated
   ↓
9. Redirect to Usage Logs
   ↓
10. See new entry with calculated emissions
    ↓
11. Dashboard updates automatically
```

### Analytics Flow
```
1. Click "Analytics"
   ↓
2. Set date range
   ↓
3. Click "Filter"
   ↓
4. See charts:
   - Daily trend line chart
   - Appliance breakdown pie chart
   ↓
5. Scroll for detailed table
   ↓
6. Export as CSV if needed
```

---

## 🎨 UI Component Map

### Navbar (All Pages)
```
┌──────────────────────────────────────────────┐
│ 🌿 Carbon Tracker | Dashboard | Appliances  │
│                    | Usage Logs | Analytics │
│                    | Settings | Logout     │
└──────────────────────────────────────────────┘
```

### Dashboard Layout
```
┌─────────────────────────────────────────┐
│ Dashboard                               │
├─────────────────────────────────────────┤
│                                         │
│  [Card] Today    [Card] Monthly        │
│  [Card] Appliances  [Card] Factor      │
│                                         │
├─────────────────────────────────────────┤
│                                         │
│  [Chart] Appliance Breakdown            │
│  [Buttons] Quick Actions                │
│                                         │
├─────────────────────────────────────────┤
│ Recent Usage Table                      │
│ (Last 5 entries)                        │
└─────────────────────────────────────────┘
```

### Appliances List Layout
```
┌─────────────────────────────────────────┐
│ Appliances          [+ Add Appliance]   │
├─────────────────────────────────────────┤
│                                         │
│ [Card] Device 1  [Card] Device 2       │
│ [Edit] [Delete]  [Edit] [Delete]       │
│                                         │
│ [Card] Device 3  [Card] Device 4       │
│ [Edit] [Delete]  [Edit] [Delete]       │
│                                         │
└─────────────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

```
User Input (Form)
      ↓
Form Validation (forms.py)
      ↓
View Processing (views.py)
      ↓
Model Saving (models.py)
      ├─→ Auto-calculation
      │   (CO2 emissions)
      │
Database Transaction
      ↓
Success Message
      ↓
Redirect/Render Template
      ↓
Display in UI
      ↓
User sees update
```

---

## 🔄 Feature Relationships

```
User Account
    ├─ Can create Household
    │   ├─ Can add Appliances
    │   │   └─ Can log Usage (for each)
    │   │       ├─ Auto-calculates CO2
    │   │       └─ Affects Dashboard
    │   │
    │   ├─ Can view Dashboard
    │   │   └─ Shows all data
    │   │
    │   ├─ Can use Analytics
    │   │   ├─ Filters Usage data
    │   │   ├─ Generates charts
    │   │   └─ Shows reports
    │   │
    │   ├─ Can change Settings
    │   │   └─ Updates region
    │   │       └─ Changes emission factor
    │   │
    │   └─ Can export Data
    │       └─ CSV file download
    │
    └─ Can manage Profile
        ├─ Change password
        └─ Logout
```

---

## 💾 Database Schema

```
┌─────────────────┐
│   User (Auth)   │
├─────────────────┤
│ id (PK)         │
│ username        │
│ email           │
│ password (hash) │
└────────┬────────┘
         │ one-to-one
         ↓
┌─────────────────────┐
│    Household        │
├─────────────────────┤
│ id (PK)             │
│ user_id (FK)        │
│ name                │
│ region              │
│ emission_factor     │
└────────┬────────────┘
         │ one-to-many
         ├─────────────────┐
         ↓                 ↓
┌─────────────────┐  ┌──────────────────┐
│    Appliance    │  │    UsageLog      │
├─────────────────┤  ├──────────────────┤
│ id (PK)         │  │ id (PK)          │
│ household_id(FK)│  │ appliance_id(FK) │
│ name            │  │ household_id(FK) │
│ power_rating    │  │ usage_date       │
│ description     │  │ usage_hours      │
│                 │  │ carbon_emissions │
└─────────────────┘  │ (calculated)     │
                     └──────────────────┘

┌──────────────────┐
│  EmissionFactor  │
├──────────────────┤
│ id (PK)          │
│ region           │
│ factor           │
└──────────────────┘
```

---

## 🎯 User Interaction Workflow

```
┌─────────────────────────────────────────────────────┐
│ New User Journey                                    │
└─────────────────────────────────────────────────────┘

Day 1:
  1. Register account
  2. Setup household (name, region)
  3. Add 5-10 appliances
  4. View empty dashboard

Day 2-7:
  1. Log daily usage
  2. Check dashboard trends
  3. View each appliance impact

Week 2+:
  1. Analyze patterns
  2. Change behavior
  3. Export reports
  4. Share progress
```

---

## 📈 Analytics Process

```
Usage Logs Table
      ↓
Group by Date
      ↓
Sum Emissions per Date
      ↓
Create Daily Data: {date: emissions}
      ↓
Chart.js Line Chart
      ↓
Display Trend
      │
      ├─→ Also Group by Appliance
      │        ↓
      │   Sum per Appliance
      │        ↓
      │   Create Pie Chart
      │        ↓
      │   Show Breakdown
      │
      └─→ Create Data Table
           with all entries
```

---

## 🔐 Security Layers

```
User Input
   ↓
Browser Validation (HTML5)
   ↓
Django Form Validation
   ↓
CSRF Token Check
   ↓
User Permission Check
   ↓
Model Validation
   ↓
Database Constraints
   ↓
Safe Storage
```

---

## 🚀 Deployment Architecture

```
┌─────────────────────────────────────────┐
│         Current (Development)           │
├─────────────────────────────────────────┤
│                                         │
│   Django Dev Server (8000)              │
│         ↓                               │
│   SQLite Database                       │
│         ↓                               │
│   Static Files (CSS, JS, Images)        │
│                                         │
└─────────────────────────────────────────┘

         ↓ (Future Production)

┌─────────────────────────────────────────┐
│      Production Setup (Optional)        │
├─────────────────────────────────────────┤
│                                         │
│   Nginx/Apache (Web Server)             │
│         ↓                               │
│   Gunicorn/uWSGI (App Server)           │
│         ↓                               │
│   Django Application                    │
│         ↓                               │
│   PostgreSQL Database                   │
│         ↓                               │
│   Redis Cache (Optional)                │
│                                         │
└─────────────────────────────────────────┘
```

---

## 📱 Responsive Breakpoints

```
Mobile (<576px)
┌──────────────┐
│   1 Column   │
│   Full Width │
│  Touch Icons │
└──────────────┘
      ↓
Tablet (576-768px)
┌──────────────────┐
│   2 Columns      │
│   Optimized Tap  │
└──────────────────┘
      ↓
Desktop (768px+)
┌────────────────────────┐
│   2-4 Columns          │
│   Optimized for Mouse  │
│   Hover Effects        │
└────────────────────────┘
```

---

## 🌈 Color Scheme

```
┌─────────────────────────────────────────┐
│ Primary Colors                          │
├─────────────────────────────────────────┤
│ 🟢 Green #28a745    - Main/Success     │
│ 🔵 Teal  #17a2b8    - Secondary/Data   │
│ 🔴 Red   #dc3545    - Danger/Delete    │
│ 🟡 Orange #ffc107   - Warning/Caution  │
│ 🟦 Blue  #007bff    - Info/Primary     │
│ ⬜ Gray  #6c757d    - Muted/Text      │
│ ⬛ Dark  #343a40    - Background       │
│ ⬜ Light #f8f9fa    - Light BG         │
└─────────────────────────────────────────┘
```

---

## ✅ Feature Checklist Map

```
┌─ Authentication (3)
│  ├─ Login ✓
│  ├─ Register ✓
│  └─ Logout ✓
│
├─ Navigation (3)
│  ├─ Navbar ✓
│  ├─ Household Display ✓
│  └─ Responsive ✓
│
├─ Appliances (5)
│  ├─ List ✓
│  ├─ Add ✓
│  ├─ Edit ✓
│  ├─ Delete ✓
│  └─ Validate ✓
│
├─ Usage Logs (6)
│  ├─ Log ✓
│  ├─ Edit ✓
│  ├─ Delete ✓
│  ├─ List ✓
│  ├─ Filter ✓
│  └─ Calculate ✓
│
├─ Dashboard (4)
│  ├─ Today Emissions ✓
│  ├─ Monthly Emissions ✓
│  ├─ Breakdown ✓
│  └─ Charts ✓
│
├─ Analytics (3)
│  ├─ Trends ✓
│  ├─ Breakdown ✓
│  └─ Filter ✓
│
├─ Settings (2)
│  ├─ Region ✓
│  └─ Emission Factor ✓
│
├─ Data Export (2)
│  ├─ Export ✓
│  └─ Confirm ✓
│
└─ Errors & UX (3)
   ├─ Errors ✓
   ├─ Success ✓
   └─ Empty State ✓
```

---

## 🎯 Quick Reference

| Want to... | Go to... | Click... |
|-----------|----------|----------|
| Register | localhost:8000 | Sign up |
| Login | localhost:8000 | Login page |
| Add appliance | /appliances/ | Add Appliance |
| Log usage | /usage-logs/ | Log Usage |
| View dashboard | / | Dashboard link |
| See analytics | /analytics/ | Analytics link |
| Change region | /settings/ | Settings link |
| Export data | /settings/ | Export button |

---

## 🌿 Start Here!

1. **Read**: START_HERE.md (5 min)
2. **Run**: `python manage.py runserver`
3. **Visit**: http://127.0.0.1:8000/
4. **Register**: Create account
5. **Use**: Start tracking! 🎉

---

**Visual guide complete! Happy tracking! 🌱**
