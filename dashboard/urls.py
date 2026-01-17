from django.urls import path
from . import views

app_name = 'dashboard'  # This is required if you use namespace

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
    path('alerts/', views.alerts, name='alerts'),
    path('resident_profiles/', views.resident_profiles, name='resident_profiles'),
    path('resident_profile/<int:profile_id>/', views.resident_profile, name='resident_profile'),
    path('resident_profile/delete/<int:profile_id>/', views.delete_resident_profile, name='delete_resident_profile'),
    path('appliances/', views.appliances, name='appliances'),
    path('add_appliance/', views.add_appliance, name='add_appliance'),
    path('delete_appliance/<int:pk>/', views.delete_appliance, name='delete_appliance'),
    path('usage_records/', views.usage_records, name='usage_records'),
    path('add_usage_record/', views.add_usage_record, name='add_usage_record'),
    path('delete_usage_record/<int:pk>/', views.delete_usage_record, name='delete_usage_record'),
    path('charts/', views.charts, name='charts'),
    path('export/', views.export, name='export'),
    path('set_default_profile/<int:profile_id>/', views.set_default_profile, name='set_default_profile'),
]
