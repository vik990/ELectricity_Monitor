from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

from .models import Resident, Appliance, UsageRecord, Alert

# ========================
# AUTH VIEWS
# ========================

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard:index')
        else:
            return render(request, 'dashboard/login.html', {'error': 'Invalid username or password'})
    return render(request, 'dashboard/login.html')

def logout_view(request):
    logout(request)
    return redirect('dashboard:login')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')

        if User.objects.filter(username=username).exists():
            return render(request, 'dashboard/register.html', {'error': 'Username already exists'})
        
        user = User.objects.create_user(username=username, password=password, email=email)
        login(request, user)
        return redirect('dashboard:index')

    return render(request, 'dashboard/register.html')


# ========================
# DASHBOARD INDEX
# ========================

@login_required
def index(request):
    total_appliances = 0
    total_energy = 0.0
    avg_daily_usage = 0.0
    estimated_savings = 0.0
    total_cost = 0.0
    trend_percentage = 0.0

    # Energy tips
    energy_tips = [
        {"text": "Turn off appliances when not in use."},
        {"text": "Use energy-efficient LED bulbs."},
        {"text": "Monitor peak hours to save energy."},
        {"text": "Check appliance efficiency monthly."}
    ]

    # Fetch only user's residents and their usage
    user_residents = Resident.objects.filter(user=request.user)
    usage_records = UsageRecord.objects.filter(resident__in=user_residents).order_by('-date')

    if usage_records.exists():
        appliances_set = set(record.appliance.name for record in usage_records)
        total_appliances = len(appliances_set)
        total_energy = sum(record.hours_used * record.appliance.power_rating / 1000 for record in usage_records)
        total_cost = total_energy * 5  # 5 MUR/kWh
        avg_daily_usage = total_energy / usage_records.count()
        estimated_savings = total_energy * 0.1

        # Weekly trend calculation
        today = timezone.now().date()
        last_week = usage_records.filter(date__gte=today - timedelta(days=7))
        prev_week = usage_records.filter(date__gte=today - timedelta(days=14), date__lt=today - timedelta(days=7))

        if prev_week.exists():
            last_week_energy = sum(r.hours_used * r.appliance.power_rating / 1000 for r in last_week)
            prev_week_energy = sum(r.hours_used * r.appliance.power_rating / 1000 for r in prev_week)
            if prev_week_energy > 0:
                trend_percentage = ((last_week_energy - prev_week_energy) / prev_week_energy) * 100

    # High usage alerts only for user's appliances
    user_appliances = Appliance.objects.filter(resident__user=request.user)
    for appliance in user_appliances:
        recent_records = UsageRecord.objects.filter(
            appliance=appliance, 
            date__gte=timezone.now().date() - timedelta(days=1)
        )
        total_hours = sum(r.hours_used for r in recent_records)

        if total_hours > appliance.threshold_hours:
            alert_msg = f"High usage alert: {appliance.name} exceeded daily threshold ({total_hours:.1f}h > {appliance.threshold_hours}h)"
            Alert.objects.get_or_create(
                user=request.user,
                appliance=appliance,
                message=alert_msg,
                alert_type='HIGH_USAGE',
                defaults={'is_read': False}
            )

    # Unread alerts
    alerts = Alert.objects.filter(user=request.user, is_read=False).order_by('-date_created')[:5]

    # Default resident profile
    resident = user_residents.filter(is_default=True).first()
    if not resident:
        resident = user_residents.first()

    has_profile = resident is not None
    resident_name = resident.full_name if resident else None

    context = {
        'total_appliances': total_appliances,
        'total_energy': round(total_energy, 2),
        'avg_daily_usage': round(avg_daily_usage, 2),
        'estimated_savings': f"{round(estimated_savings, 2)} MUR",
        'total_cost': round(total_cost, 2),
        'trend_percentage': round(trend_percentage, 1),
        'energy_tips': energy_tips,
        'alerts': alerts,
        'has_profile': has_profile,
        'resident': resident,
        'resident_name': resident_name,
    }

    return render(request, 'dashboard/index.html', context)


# ========================
# RESIDENT PROFILE VIEWS
# ========================

@login_required
def resident_profiles(request):
    profiles = Resident.objects.filter(user=request.user)
    total_profiles = profiles.count()
    return render(request, 'dashboard/resident_profiles.html', {'profiles': profiles, 'total_profiles': total_profiles})

@login_required
def resident_profile(request, profile_id):
    profile = get_object_or_404(Resident, id=profile_id, user=request.user)

    # Monthly usage summary
    from django.db.models import Sum
    today = timezone.now().date()
    month_records = UsageRecord.objects.filter(
        resident=profile,
        date__year=today.year,
        date__month=today.month
    ).select_related('appliance')

    appliance_breakdown = {}
    total_energy = 0
    total_cost = 0
    for record in month_records:
        energy = record.hours_used * record.appliance.power_rating / 1000
        cost = energy * 5
        total_energy += energy
        total_cost += cost
        appliance_breakdown.setdefault(record.appliance.name, {'energy':0,'cost':0,'hours':0})
        appliance_breakdown[record.appliance.name]['energy'] += energy
        appliance_breakdown[record.appliance.name]['cost'] += cost
        appliance_breakdown[record.appliance.name]['hours'] += record.hours_used

    monthly_usage = {
        'month_name': today.strftime('%B'),
        'year': today.year,
        'total_energy': round(total_energy,2),
        'total_cost': round(total_cost,2),
        'appliance_breakdown': appliance_breakdown
    }

    return render(request, 'dashboard/resident_profile.html', {
        'resident': profile,
        'monthly_usage': monthly_usage
    })


@login_required
def delete_resident_profile(request, profile_id):
    profile = get_object_or_404(Resident, id=profile_id, user=request.user)
    profile.delete()
    return redirect('dashboard:resident_profiles')


# ========================
# APPLIANCE & USAGE VIEWS
# ========================

@login_required
def appliances(request):
    appliances_list = Appliance.objects.filter(resident__user=request.user)
    return render(request, 'dashboard/appliances.html', {'appliances': appliances_list})

@login_required
def usage_records(request):
    user_residents = Resident.objects.filter(user=request.user)
    records = UsageRecord.objects.filter(resident__in=user_residents).order_by('-date')
    return render(request, 'dashboard/usage_records.html', {'usage_records': records})
