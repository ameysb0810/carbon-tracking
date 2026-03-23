from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from tracker.models import Household, Appliance, UsageLog
from datetime import date


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=False)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email


class HouseholdForm(forms.ModelForm):
    class Meta:
        model = Household
        fields = ('name', 'region')
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your household name'
            }),
            'region': forms.Select(attrs={
                'class': 'form-control'
            }),
        }


class ApplianceForm(forms.ModelForm):
    class Meta:
        model = Appliance
        fields = ('name', 'power_rating', 'description')
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Washing Machine, Refrigerator',
            }),
            'power_rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Power rating in watts (e.g., 1500)',
                'step': '0.1',
                'min': '0.1'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Optional description of the appliance',
                'rows': 3
            }),
        }


class UsageLogForm(forms.ModelForm):
    appliance = forms.ModelChoiceField(
        queryset=Appliance.objects.none(),
        widget=forms.Select(attrs={
            'class': 'form-control',
        })
    )

    class Meta:
        model = UsageLog
        fields = ('appliance', 'usage_date', 'usage_hours')
        widgets = {
            'usage_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'usage_hours': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Usage hours (e.g., 2.5)',
                'step': '0.1',
                'min': '0'
            }),
        }

    def __init__(self, household, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['appliance'].queryset = household.appliances.all()
        self.fields['usage_date'].initial = date.today()


class FilterUsageForm(forms.Form):
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
        }),
        required=False
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
        }),
        required=False
    )
    appliance = forms.ModelChoiceField(
        queryset=Appliance.objects.none(),
        widget=forms.Select(attrs={
            'class': 'form-control',
        }),
        required=False
    )

    def __init__(self, household, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['appliance'].queryset = household.appliances.all()
