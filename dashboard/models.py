from django.db import models
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings

class Resident(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    profile_name = models.CharField(max_length=100, help_text="Name for this profile (e.g., 'Main Household', 'Vacation Home')")
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    email_password = models.CharField(max_length=100, blank=True, help_text="Email account password (for sending alerts)")
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    household_size = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_default = models.BooleanField(default=False, help_text="Set as default profile for alerts")

    class Meta:
        unique_together = ['user', 'profile_name']

    def __str__(self):
        return f"{self.profile_name} - {self.full_name} ({self.user.username})"

    def __str__(self):
        return f"{self.full_name} ({self.user.username})"

    def get_monthly_usage(self, year=None, month=None):
        """Get monthly usage summary for this resident's appliances"""
        from django.db.models import Sum
        from django.utils import timezone
        import calendar

        if not year:
            year = timezone.now().year
        if not month:
            month = timezone.now().month

        # Get first and last day of the month
        from datetime import date
        start_date = date(year, month, 1)
        end_date = date(year, month, calendar.monthrange(year, month)[1])

        # Get all usage records for this resident's appliances in the month
        # Note: Usage records are shared across all users, so we get all records for the month
        usage_records = UsageRecord.objects.filter(
            date__gte=start_date,
            date__lte=end_date
        )

        total_energy = 0
        total_cost = 0
        appliance_breakdown = {}

        for record in usage_records:
            energy = record.hours_used * record.appliance.power_rating / 1000  # kWh
            cost = energy * 5  # MUR/kWh
            total_energy += energy
            total_cost += cost

            if record.appliance.name not in appliance_breakdown:
                appliance_breakdown[record.appliance.name] = {'energy': 0, 'cost': 0, 'hours': 0}
            appliance_breakdown[record.appliance.name]['energy'] += energy
            appliance_breakdown[record.appliance.name]['cost'] += cost
            appliance_breakdown[record.appliance.name]['hours'] += record.hours_used

        return {
            'year': year,
            'month': month,
            'total_energy': round(total_energy, 2),
            'total_cost': round(total_cost, 2),
            'appliance_breakdown': appliance_breakdown,
            'month_name': calendar.month_name[month]
        }

    def send_high_usage_alert(self, current_usage, threshold):
        """Send email alert for high usage using Django's email backend"""
        subject = f"High Electricity Usage Alert - {self.full_name}"
        message = f"""
Dear {self.full_name},

This is an automated alert from your Household Electricity Monitoring System.

HIGH USAGE DETECTED:
- Current monthly usage: {current_usage['total_energy']} kWh
- Estimated cost: MUR {current_usage['total_cost']}
- Threshold exceeded for: {threshold}

Monthly Usage Breakdown:
"""

        for appliance, data in current_usage['appliance_breakdown'].items():
            message += f"- {appliance}: {data['energy']:.2f} kWh (MUR {data['cost']:.2f})\n"

        message += f"""
Please review your electricity consumption and consider energy-saving measures.

Best regards,
Household Electricity Monitoring System
"""

        try:
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[self.email],
                fail_silently=False,
            )
            return True
        except Exception as e:
            print(f"Failed to send email to {self.email}: {e}")
            return False

    def send_alert(self, subject, message):
        """Send email alert to resident using Django's email backend"""
        try:
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[self.email],
                fail_silently=False,
            )
            return True
        except Exception as e:
            print(f"Failed to send email to {self.email}: {e}")
            return False

class Appliance(models.Model):
    name = models.CharField(max_length=100)
    power_rating = models.FloatField(help_text="Power rating in watts")
    threshold_hours = models.FloatField(default=8.0, help_text="Daily usage threshold in hours")
    is_critical = models.BooleanField(default=False, help_text="Requires digital meter monitoring")
    priority_level = models.IntegerField(default=1, choices=[(1, 'Low'), (2, 'Medium'), (3, 'High')], help_text="Monitoring priority")

    def __str__(self):
        return self.name

    def get_priority_display(self):
        return dict(self._meta.get_field('priority_level').choices)[self.priority_level]

    def should_be_critical(self):
        """Determine if appliance should be marked as critical based on usage patterns"""
        recent_usage = UsageRecord.objects.filter(appliance=self).order_by('-date')[:30]  # Last 30 days
        if recent_usage.exists():
            avg_daily_usage = sum(record.hours_used for record in recent_usage) / len(recent_usage)
            # High power consumption or frequent usage suggests critical monitoring
            if self.power_rating > 1000 or avg_daily_usage > self.threshold_hours * 0.8:
                return True
        return False

class UsageRecord(models.Model):
    appliance = models.ForeignKey(Appliance, on_delete=models.CASCADE)
    date = models.DateField()
    hours_used = models.FloatField(help_text="Number of hours used")

    def __str__(self):
        return f"{self.appliance.name} - {self.date}"

class Alert(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    appliance = models.ForeignKey(Appliance, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    alert_type = models.CharField(max_length=20, default='GENERAL')
    date_created = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    email_sent = models.BooleanField(default=False)

    def __str__(self):
        return f"Alert for {self.user.username}: {self.message}"

    def save(self, *args, **kwargs):
        """Override save to send email alerts"""
        is_new = self.pk is None
        super().save(*args, **kwargs)

        # Send email for new high usage alerts
        if is_new and not self.email_sent and self.alert_type in ['HIGH_USAGE', 'CRITICAL']:
            self.send_email_alert()

    def send_email_alert(self):
        """Send email alert to user's default profile"""
        try:
            # Get user's default profile
            default_profile = Resident.objects.filter(user=self.user, is_default=True).first()
            if not default_profile:
                # If no default profile, get the first active profile
                default_profile = Resident.objects.filter(user=self.user, is_active=True).first()

            if default_profile and default_profile.email:
                subject = f"Electricity Dashboard Alert - {self.alert_type.replace('_', ' ').title()}"

                # Get current month usage for context
                current_usage = default_profile.get_monthly_usage() if default_profile else None

                message = f"""
Dear {default_profile.full_name},

{self.message}

"""
                if current_usage:
                    message += f"""
Current Month Usage Summary:
- Total Energy: {current_usage.get('total_energy', 0):.2f} kWh
- Total Cost: MUR {current_usage.get('total_cost', 0):.2f}
- Average Daily Usage: {current_usage.get('avg_daily', 0):.2f} kWh

"""

                message += f"""
Please monitor your electricity usage carefully.

Best regards,
Electricity Dashboard Team

---
This is an automated alert from your Household Electricity Monitoring System.
Alert Date: {self.date_created.strftime('%Y-%m-%d %H:%M')}
                """

                # Send email using resident's credentials
                success = default_profile.send_alert(subject, message)
                
                if success:
                    self.email_sent = True
                    self.save(update_fields=['email_sent'])
                    return True
                else:
                    return False

        except Exception as e:
            print(f"Failed to send email alert: {e}")
            return False

        return False