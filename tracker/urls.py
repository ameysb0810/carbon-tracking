from django.urls import path
from tracker import views

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard
    path('', views.dashboard_view, name='dashboard'),
    path('household-setup/', views.household_setup, name='household_setup'),
    
    # Appliances
    path('appliances/', views.appliances_list, name='appliances_list'),
    path('appliances/add/', views.add_appliance, name='add_appliance'),
    path('appliances/<int:appliance_id>/edit/', views.edit_appliance, name='edit_appliance'),
    path('appliances/<int:appliance_id>/delete/', views.delete_appliance, name='delete_appliance'),
    
    # Usage Logs
    path('usage-logs/', views.usage_logs_list, name='usage_logs_list'),
    path('usage-logs/add/', views.add_usage_log, name='add_usage_log'),
    path('usage-logs/<int:log_id>/edit/', views.edit_usage_log, name='edit_usage_log'),
    path('usage-logs/<int:log_id>/delete/', views.delete_usage_log, name='delete_usage_log'),
    
    # Settings & Analytics
    path('settings/', views.settings_view, name='settings'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('export/', views.export_data, name='export_data'),
]
