from django.contrib.auth.forms import User
from django.db import models

# Create your models here.
class TravelCompany(models.Model):
    company_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    website = models.URLField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()

class TravelOptions(models.Model):
    travel_id = models.AutoField(primary_key=True)
    type = models.CharField(max_length=20, choices=[('flight', 'Flight'), ('train', 'Train'), ('bus', 'Bus')])
    source = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)
    date = models.DateField()
    time = models.TimeField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_seats = models.IntegerField()
    travel_company_id = models.ForeignKey(TravelCompany, on_delete=models.CASCADE)

class Booking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    travel_id = models.ForeignKey(TravelOptions, on_delete=models.CASCADE)
    booking_date = models.DateField()
    booking_time = models.TimeField()
    booking_status = models.CharField(max_length=20, choices=[('confirmed', 'Confirmed'), ('cancelled', 'Cancelled')])
    booking_amount = models.DecimalField(max_digits=10, decimal_places=2)
    booking_seats = models.IntegerField()

