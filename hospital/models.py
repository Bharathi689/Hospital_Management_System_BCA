from django.db import models

# Patient Registration
class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    disease = models.CharField(max_length=200)
    admission_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

# Doctor Management
class Doctor(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    def __str__(self):
        return self.name

# Appointment Booking
class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()

# Pharmacy Management
class Medicine(models.Model):
    name = models.CharField(max_length=100)
    stock = models.IntegerField()
    price = models.FloatField()
    expiry_date = models.DateField()

# Lab Reports
class LabReport(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    test_name = models.CharField(max_length=100)
    result = models.TextField()
    date = models.DateField(auto_now_add=True)

# Billing System
class Bill(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    amount = models.FloatField()
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

# Blood Donation Alerts
class BloodDonor(models.Model):
    name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5)
    phone = models.CharField(max_length=15)

# Organ Donation Registration
class OrganDonor(models.Model):
    name = models.CharField(max_length=100)
    organ = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

# Dead Body Donation Registration
class BodyDonor(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    address = models.TextField()

# Notification System
class Notification(models.Model):
    message = models.TextField()
    date = models.DateTimeField(auto_now_add=True)