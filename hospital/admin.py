from django.contrib import admin
from .models import *

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Appointment)
admin.site.register(Medicine)
admin.site.register(LabReport)
admin.site.register(Bill)
admin.site.register(BloodDonor)
admin.site.register(OrganDonor)
admin.site.register(BodyDonor)
admin.site.register(Notification)