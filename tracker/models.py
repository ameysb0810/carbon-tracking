from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import datetime

class Household(models.Model):
    """Represents a household with a user"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    region = models.CharField(
        max_length=50,
        choices=[
            ('US', 'United States'),
            ('UK', 'United Kingdom'),
            ('EU', 'European Union'),
            ('ASIA', 'Asia'),
            ('INDIA', 'India'),
            ('OTHER', 'Other'),
        ],
        default='INDIA'
    )
    emission_factor = models.FloatField(default=0.73)  # kg CO2 per kWh for India
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.user.username})"


class Appliance(models.Model):
    """Represents an appliance in a household"""
    household = models.ForeignKey(Household, on_delete=models.CASCADE, related_name='appliances')
    name = models.CharField(max_length=200)
    power_rating = models.FloatField(validators=[MinValueValidator(0.1)])  # in watts
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.power_rating}W)"


class UsageLog(models.Model):
    """Represents usage of an appliance"""
    appliance = models.ForeignKey(Appliance, on_delete=models.CASCADE, related_name='usage_logs')
    household = models.ForeignKey(Household, on_delete=models.CASCADE, related_name='usage_logs')
    usage_hours = models.FloatField(validators=[MinValueValidator(0)])
    usage_date = models.DateField()
    carbon_emissions = models.FloatField(default=0)  # in kg CO2
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-usage_date']

    def save(self, *args, **kwargs):
        # Calculate carbon emissions: (power_rating in kW) * usage_hours * emission_factor
        power_in_kw = self.appliance.power_rating / 1000
        self.carbon_emissions = power_in_kw * self.usage_hours * self.household.emission_factor
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.appliance.name} - {self.usage_date} ({self.usage_hours}h)"


class EmissionFactor(models.Model):
    """Stores emission factors for different regions"""
    region = models.CharField(max_length=50, unique=True)
    factor = models.FloatField(help_text="kg CO2 per kWh")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.region}: {self.factor} kg CO2/kWh"
