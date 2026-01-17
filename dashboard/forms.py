from django import forms
from .models import Appliance, UsageRecord, Resident

class ApplianceForm(forms.ModelForm):
    class Meta:
        model = Appliance
        fields = ['name', 'power_rating', 'threshold_hours', 'is_critical', 'priority_level']

class UsageRecordForm(forms.ModelForm):
    class Meta:
        model = UsageRecord
        fields = ['appliance', 'date', 'hours_used']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

class ResidentForm(forms.ModelForm):
    email_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter email password for alerts'}),
        required=False,
        help_text="Password for your email account (used to send usage alerts)"
    )

    class Meta:
        model = Resident
        fields = ['profile_name', 'full_name', 'email', 'email_password', 'phone', 'address', 'household_size', 'is_default']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
