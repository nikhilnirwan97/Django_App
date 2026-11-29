from decimal import Decimal
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class RideCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True)
    vehicle_type = models.CharField(max_length=80, default='Hatchback')
    subtitle = models.CharField(max_length=200)
    description = models.TextField()
    capacity = models.PositiveIntegerField(default=4)
    base_fare = models.DecimalField(max_digits=8, decimal_places=2, default=50.00)
    per_km_rate = models.DecimalField(max_digits=6, decimal_places=2, default=14.00)
    icon_name = models.CharField(max_length=50, default='car')

    class Meta:
        ordering = ['base_fare']
        verbose_name_plural = 'Ride Categories'

    def __str__(self):
        return f"{self.name} ({self.vehicle_type})"

    def estimate_fare(self, distance_km):
        dist = Decimal(str(max(1.0, float(distance_km))))
        fare = self.base_fare + (dist * self.per_km_rate)
        return fare.quantize(Decimal('0.01'))


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings')
    passenger_name = models.CharField(max_length=120)
    passenger_phone = models.CharField(max_length=20)
    ride_category = models.ForeignKey(RideCategory, on_delete=models.CASCADE, related_name='bookings')
    pickup_location = models.CharField(max_length=255)
    drop_location = models.CharField(max_length=255)
    distance_km = models.DecimalField(max_digits=6, decimal_places=2, default=5.00)
    fare = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.passenger_name} - {self.ride_category.name} (₹{self.fare})"
