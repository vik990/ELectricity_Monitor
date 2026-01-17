from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # ----------------------
    # Auth
    # ----------------------
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),

    # ----------------------
    # Dashboard Home
    # ----------------------
    path('', views.index, name='index'),

    # ----------------------
    # Resident Profiles
    # ----------------------
    path('residents/', views.resident_profiles, name='resident_profiles'),
    path('residents/add/', views.resident_profile, name='add_resident_profile'),  # can handle add/edit in one view
    path('residents/<int:profile_id>/', views.resident_profile, name='resident_details'),
    path('residents/<int:profile_id>/delete/', views.delete_resident_profile, name='delete_resident_profile'),
    path('residents/<int:profile_id>/edit/', views.resident_profile, name='edit_resident_profile'),
    path('residents/<int:profile_id>/set-default/', views.set_default_resident_profile, name='set_default_profile'),

    # ----------------------
    # Appliances
    # ----------------------
    path('appliances/', views.appliances, name='appliances'),
    path('appliances/add/', views.add_appliance, name='add_appliance'),
    path('appliances/<int:appliance_id>/delete/', views.delete_appliance, name='delete_appliance'),
    path('appliances/critical/', views.critical_appliances, name='critical_appliances'),

    # ----------------------
    # Usage Records
    # ----------------------
    path('usage-records/', views.usage_records, name='usage_records'),
    path('usage-records/add/', views.add_usage_record, name='add_usage_record'),
    path('usage-records/<int:record_id>/delete/', views.delete_usage_record, name='delete_usage_record'),

    # ----------------------
    # Alerts
    # ----------------------
    path('alerts/mark-read/<int:alert_id>/', views.mark_alert_read, name='mark_alert_read'),
    path('alerts/send-manual/<int:profile_id>/', views.send_manual_alert, name='send_manual_alert'),
]
