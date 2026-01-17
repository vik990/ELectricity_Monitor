from django.contrib import admin
from .models import Resident, Appliance, UsageRecord, Alert

admin.site.register(Resident)
admin.site.register(Appliance)
admin.site.register(UsageRecord)
admin.site.register(Alert)
