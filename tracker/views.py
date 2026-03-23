from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Sum, Q
from datetime import datetime, timedelta, date
import json

from tracker.models import Household, Appliance, UsageLog
from tracker.forms import (
    UserRegistrationForm, HouseholdForm, ApplianceForm, 
    UsageLogForm, FilterUsageForm
)


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'tracker/login.html')


def register_view(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            
            # Auto-create household for new user
            household_name = f"{user.first_name}'s Household" if user.first_name else f"{username}'s Household"
            Household.objects.create(user=user, name=household_name)
            
            # Auto-login
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Carbon Tracker.')
            return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = UserRegistrationForm()
    
    return render(request, 'tracker/register.html', {'form': form})


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required(login_url='login')
def dashboard_view(request):
    """Main dashboard view"""
    try:
        household = request.user.household
    except Household.DoesNotExist:
        return redirect('household_setup')
    
    # Get today's emissions
    today = date.today()
    today_emissions = UsageLog.objects.filter(
        household=household,
        usage_date=today
    ).aggregate(total=Sum('carbon_emissions'))['total'] or 0
    
    # Get this month's emissions
    first_day = today.replace(day=1)
    month_emissions = UsageLog.objects.filter(
        household=household,
        usage_date__gte=first_day
    ).aggregate(total=Sum('carbon_emissions'))['total'] or 0
    
    # Get appliance breakdown for this month
    appliance_emissions = UsageLog.objects.filter(
        household=household,
        usage_date__gte=first_day
    ).values('appliance__name').annotate(total=Sum('carbon_emissions')).order_by('-total')
    
    # Get recent usage logs
    recent_logs = UsageLog.objects.filter(
        household=household
    ).select_related('appliance')[:5]
    
    context = {
        'household': household,
        'today_emissions': round(today_emissions, 2),
        'month_emissions': round(month_emissions, 2),
        'appliance_emissions': appliance_emissions,
        'recent_logs': recent_logs,
        'appliances_count': household.appliances.count(),
    }
    
    return render(request, 'tracker/dashboard.html', context)


@login_required(login_url='login')
def household_setup(request):
    """Setup household view"""
    try:
        household = request.user.household
        return redirect('dashboard')
    except Household.DoesNotExist:
        pass
    
    if request.method == 'POST':
        form = HouseholdForm(request.POST)
        if form.is_valid():
            household = form.save(commit=False)
            household.user = request.user
            household.save()
            messages.success(request, 'Household created successfully!')
            return redirect('dashboard')
    else:
        form = HouseholdForm()
    
    return render(request, 'tracker/household_setup.html', {'form': form})


@login_required(login_url='login')
def appliances_list(request):
    """List all appliances"""
    household = get_object_or_404(Household, user=request.user)
    appliances = household.appliances.all()
    
    context = {
        'household': household,
        'appliances': appliances,
    }
    
    return render(request, 'tracker/appliances_list.html', context)


@login_required(login_url='login')
def add_appliance(request):
    """Add a new appliance"""
    household = get_object_or_404(Household, user=request.user)
    
    if request.method == 'POST':
        form = ApplianceForm(request.POST)
        if form.is_valid():
            appliance = form.save(commit=False)
            appliance.household = household
            appliance.save()
            messages.success(request, f'Appliance "{appliance.name}" added successfully!')
            return redirect('appliances_list')
    else:
        form = ApplianceForm()
    
    context = {
        'household': household,
        'form': form,
    }
    
    return render(request, 'tracker/appliance_form.html', context)


@login_required(login_url='login')
def edit_appliance(request, appliance_id):
    """Edit an appliance"""
    household = get_object_or_404(Household, user=request.user)
    appliance = get_object_or_404(Appliance, id=appliance_id, household=household)
    
    if request.method == 'POST':
        form = ApplianceForm(request.POST, instance=appliance)
        if form.is_valid():
            form.save()
            messages.success(request, f'Appliance "{appliance.name}" updated successfully!')
            return redirect('appliances_list')
    else:
        form = ApplianceForm(instance=appliance)
    
    context = {
        'household': household,
        'form': form,
        'appliance': appliance,
        'edit': True,
    }
    
    return render(request, 'tracker/appliance_form.html', context)


@login_required(login_url='login')
@require_POST
def delete_appliance(request, appliance_id):
    """Delete an appliance"""
    household = get_object_or_404(Household, user=request.user)
    appliance = get_object_or_404(Appliance, id=appliance_id, household=household)
    appliance_name = appliance.name
    appliance.delete()
    messages.success(request, f'Appliance "{appliance_name}" deleted successfully!')
    return redirect('appliances_list')


@login_required(login_url='login')
def usage_logs_list(request):
    """List all usage logs"""
    household = get_object_or_404(Household, user=request.user)
    usage_logs = household.usage_logs.select_related('appliance')
    
    # Filter form
    form = FilterUsageForm(household, request.GET)
    if form.is_valid() and any(form.cleaned_data.values()):
        if form.cleaned_data.get('start_date'):
            usage_logs = usage_logs.filter(usage_date__gte=form.cleaned_data['start_date'])
        if form.cleaned_data.get('end_date'):
            usage_logs = usage_logs.filter(usage_date__lte=form.cleaned_data['end_date'])
        if form.cleaned_data.get('appliance'):
            usage_logs = usage_logs.filter(appliance=form.cleaned_data['appliance'])
    
    # Pagination
    from django.core.paginator import Paginator
    paginator = Paginator(usage_logs, 10)
    page = request.GET.get('page', 1)
    logs = paginator.get_page(page)
    
    context = {
        'household': household,
        'logs': logs,
        'form': form,
    }
    
    return render(request, 'tracker/usage_logs_list.html', context)


@login_required(login_url='login')
def add_usage_log(request):
    """Add a new usage log"""
    household = get_object_or_404(Household, user=request.user)
    
    if request.method == 'POST':
        form = UsageLogForm(household, request.POST)
        if form.is_valid():
            usage_log = form.save(commit=False)
            usage_log.household = household
            usage_log.save()
            messages.success(request, 'Usage logged successfully!')
            return redirect('usage_logs_list')
    else:
        form = UsageLogForm(household)
    
    context = {
        'household': household,
        'form': form,
    }
    
    return render(request, 'tracker/usage_log_form.html', context)


@login_required(login_url='login')
def edit_usage_log(request, log_id):
    """Edit a usage log"""
    household = get_object_or_404(Household, user=request.user)
    usage_log = get_object_or_404(UsageLog, id=log_id, household=household)
    
    if request.method == 'POST':
        form = UsageLogForm(household, request.POST, instance=usage_log)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usage log updated successfully!')
            return redirect('usage_logs_list')
    else:
        form = UsageLogForm(household, instance=usage_log)
    
    context = {
        'household': household,
        'form': form,
        'usage_log': usage_log,
        'edit': True,
    }
    
    return render(request, 'tracker/usage_log_form.html', context)


@login_required(login_url='login')
@require_POST
def delete_usage_log(request, log_id):
    """Delete a usage log"""
    household = get_object_or_404(Household, user=request.user)
    usage_log = get_object_or_404(UsageLog, id=log_id, household=household)
    usage_log.delete()
    messages.success(request, 'Usage log deleted successfully!')
    return redirect('usage_logs_list')


@login_required(login_url='login')
def settings_view(request):
    """Settings and preferences"""
    household = get_object_or_404(Household, user=request.user)
    
    if request.method == 'POST':
        form = HouseholdForm(request.POST, instance=household)
        if form.is_valid():
            form.save()
            messages.success(request, 'Settings updated successfully!')
            return redirect('settings')
    else:
        form = HouseholdForm(instance=household)
    
    context = {
        'household': household,
        'form': form,
    }
    
    return render(request, 'tracker/settings.html', context)


@login_required(login_url='login')
def export_data(request):
    """Export usage data as CSV"""
    import csv
    from django.http import HttpResponse
    
    household = get_object_or_404(Household, user=request.user)
    usage_logs = household.usage_logs.select_related('appliance').order_by('-usage_date')
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="carbon_tracking_{datetime.now().strftime("%Y%m%d")}.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Date', 'Appliance', 'Usage Hours', 'Power Rating (W)', 'Carbon Emissions (kg CO2)'])
    
    for log in usage_logs:
        writer.writerow([
            log.usage_date,
            log.appliance.name,
            log.usage_hours,
            log.appliance.power_rating,
            f'{log.carbon_emissions:.2f}'
        ])
    
    return response


@login_required(login_url='login')
def analytics_view(request):
    """Analytics and detailed reports"""
    household = get_object_or_404(Household, user=request.user)
    
    # Get date range
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    
    if start_date:
        start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
    else:
        start_date = date.today() - timedelta(days=30)
    
    if end_date:
        end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
    else:
        end_date = date.today()
    
    # Get usage logs in date range
    usage_logs = UsageLog.objects.filter(
        household=household,
        usage_date__gte=start_date,
        usage_date__lte=end_date
    ).select_related('appliance').order_by('usage_date')
    
    # Calculate statistics
    total_emissions = usage_logs.aggregate(total=Sum('carbon_emissions'))['total'] or 0
    
    # Daily emissions
    daily_data = {}
    for log in usage_logs:
        if log.usage_date not in daily_data:
            daily_data[log.usage_date] = 0
        daily_data[log.usage_date] += log.carbon_emissions
    
    # Appliance breakdown
    appliance_data = {}
    for log in usage_logs:
        if log.appliance.name not in appliance_data:
            appliance_data[log.appliance.name] = 0
        appliance_data[log.appliance.name] += log.carbon_emissions
    
    appliance_data = sorted(appliance_data.items(), key=lambda x: x[1], reverse=True)
    
    context = {
        'household': household,
        'start_date': start_date,
        'end_date': end_date,
        'total_emissions': round(total_emissions, 2),
        'daily_data': json.dumps({str(k): round(v, 2) for k, v in daily_data.items()}),
        'appliance_data': appliance_data,
        'usage_logs': usage_logs,
    }
    
    return render(request, 'tracker/analytics.html', context)
