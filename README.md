# 🌿 Carbon Tracker - Household Carbon Footprint Application

A modern, full-featured Django web application for tracking household carbon emissions from appliance usage.

## ✨ Features

### Authentication & Security (FE-1, FE-2, FE-3)
- User registration and login system
- Form validation with inline error messages
- Secure logout functionality

### Dashboard & Navigation (FE-4, FE-5, FE-6)
- Beautiful, responsive dashboard
- Persistent navigation bar with household name display
- Mobile-optimized design for all screen sizes
- Real-time emission tracking

### Appliance Management (FE-7 to FE-11)
- Add, edit, and delete appliances
- Power rating input with validation
- Appliance descriptions and metadata
- Confirmation prompts before deletion
- Inline form validation

### Usage Logging (FE-12 to FE-17)
- Log daily appliance usage
- Date selector for past usage logging
- Dropdown appliance selection
- Usage hours with decimal support
- Edit and delete logged entries
- Pagination for large datasets

### Carbon Dashboard & Visualization (FE-18 to FE-21)
- Today's emissions display
- Monthly emissions summary
- Emissions breakdown by appliance
- Interactive pie/doughnut charts using Chart.js
- Visual trend tracking

### Analytics & Data Visualization (FE-22 to FE-24)
- Filter data by date range
- Detailed analytics page
- Daily emissions line chart
- Appliance breakdown doughnut chart
- Chart tooltips and legends
- Loading states and empty state handling

### Settings & Emission Factors (FE-25, FE-26)
- View current emission factor
- Change household region
- Automatic recalculation of emissions
- Display of regional emission factors

### Error Handling & Feedback (FE-27 to FE-29)
- Clear error messages
- Success confirmations
- Empty state guidance
- Helpful tooltips

### Data Export (FE-30, FE-31)
- Export all data as CSV
- Confirmation before download
- Date-stamped filenames

### Accessibility & Usability (FE-32, FE-33)
- Clean, readable fonts
- Clear labels on all inputs
- Keyboard-friendly forms
- WCAG compliant color contrast
- Responsive design for all devices

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Django 5.2.1
- pip (Python package manager)

### Installation

1. **Navigate to the project directory:**
   ```bash
   cd carbon_tracking
   ```

2. **Install dependencies:**
   ```bash
   pip install django
   ```

3. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (optional, for admin panel):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser and visit:**
   - **Main Application:** http://127.0.0.1:8000/
   - **Admin Panel:** http://127.0.0.1:8000/admin/

## 📋 Usage

### 1. Register or Login
- Click on "Sign up" to create a new account
- Or login with existing credentials

### 2. Setup Your Household
- Enter your household name
- Select your region (affects emission calculations)

### 3. Add Appliances
- Go to Appliances section
- Click "Add Appliance"
- Enter appliance name and power rating (in watts)
- Save

### 4. Log Usage
- Go to Usage Logs section
- Click "Log Usage"
- Select appliance, date, and hours used
- Save

### 5. View Analytics
- Check Dashboard for quick overview
- Go to Analytics for detailed reports
- Use date filters to analyze specific periods
- Export data as CSV

## 📊 Emission Calculation Formula

```
Carbon Emissions (kg CO2) = 
    (Appliance Power Rating in kW) × 
    (Usage Hours) × 
    (Emission Factor for Your Region)
```

### Regional Emission Factors
- **United States:** 0.92 kg CO2/kWh
- **United Kingdom:** 0.48 kg CO2/kWh
- **European Union:** 0.42 kg CO2/kWh
- **India:** 0.73 kg CO2/kWh
- **Asia (Other):** 0.65 kg CO2/kWh

### Example
A 1500W washing machine running for 2 hours in India:
- Power: 1.5 kW
- Usage: 2 hours
- Emission Factor: 0.73 kg CO2/kWh
- **Result:** 1.5 × 2 × 0.73 = **2.19 kg CO2**

## 🗂️ Project Structure

```
carbon_tracking/
├── carbon_tracking/          # Main Django project
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
│
├── tracker/                  # Main app
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Form definitions
│   ├── urls.py              # App URL routing
│   └── migrations/          # Database migrations
│
├── templates/tracker/        # HTML templates
│   ├── base.html            # Base template
│   ├── login.html           # Login page
│   ├── register.html        # Registration page
│   ├── dashboard.html       # Dashboard
│   ├── appliances_list.html # Appliances list
│   ├── appliance_form.html  # Add/Edit appliance
│   ├── usage_logs_list.html # Usage logs
│   ├── usage_log_form.html  # Add/Edit usage
│   ├── analytics.html       # Analytics dashboard
│   ├── settings.html        # Settings page
│   └── household_setup.html # Initial setup
│
├── static/
│   ├── css/
│   │   └── style.css        # Modern styling
│   └── js/                  # JavaScript files
│
├── db.sqlite3               # SQLite database
├── manage.py                # Django management
└── README.md                # This file
```

## 🎨 Design Features

### Modern UI/UX
- Gradient backgrounds and card designs
- Smooth animations and transitions
- Responsive Bootstrap 5 framework
- Font Awesome icons
- Color-coded metrics and alerts

### Color Scheme
- **Primary:** Green (#28a745) - Eco-friendly
- **Secondary:** Teal (#17a2b8) - Data/Analytics
- **Success:** Green - Positive actions
- **Danger:** Red - Delete/Warning
- **Info:** Blue - Information
- **Warning:** Orange - Caution

## 🔐 Security Features

- CSRF protection on all forms
- Password hashing for user accounts
- Login required decorators on protected views
- Form validation and error handling
- SQL injection protection via ORM

## 📱 Responsive Breakpoints

- **Desktop:** 1200px and above
- **Tablet:** 768px to 1199px
- **Mobile:** Below 768px

## 🛠️ Technologies Used

- **Backend:** Django 5.2.1
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Charts:** Chart.js 4.4.0
- **Icons:** Font Awesome 6.4.0
- **Python:** 3.8+

## 📝 Database Models

### Household
- Stores user household information
- Links to Django User model
- Stores region and emission factor

### Appliance
- Represents household appliances
- Stores power rating in watts
- Linked to Household

### UsageLog
- Records appliance usage
- Stores date, hours, and calculated emissions
- Auto-calculates emissions on save
- Linked to both Appliance and Household

### EmissionFactor
- Stores regional emission factors
- Used for carbon calculation

## 🚀 Performance Optimization

- Database query optimization with `select_related()`
- Pagination for large datasets
- Static file handling
- Responsive image loading

## 🐛 Troubleshooting

### Port 8000 Already in Use
```bash
python manage.py runserver 8001
```

### Database Issues
```bash
python manage.py migrate --run-syncdb
```

### Missing Migrations
```bash
python manage.py makemigrations tracker
python manage.py migrate
```

## 📄 License

This project is open source and available for personal and educational use.

## 👨‍💻 Author

Created with ❤️ for sustainable living tracking.

---

**Start tracking your household's carbon footprint today!** 🌍

For issues or suggestions, please update the application accordingly.
