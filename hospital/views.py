from django.shortcuts import render
from .models import *

def dashboard(request):
    context = {
        "patients": Patient.objects.count(),
        "doctors": Doctor.objects.count(),
        "appointments": Appointment.objects.count(),
        "blood_donors": BloodDonor.objects.count(),
        "organ_donors": OrganDonor.objects.count(),
    }
    return render(request, 'dashboard.html', context)