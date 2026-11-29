from django.contrib import admin
from .models import RideCategory, Booking


@admin.register(RideCategory)
class RideCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'vehicle_type', 'capacity', 'base_fare', 'per_km_rate')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('passenger_name', 'passenger_phone', 'ride_category', 'pickup_location', 'drop_location', 'fare', 'created_at')
    list_filter = ('ride_category',)
    search_fields = ('passenger_name', 'passenger_phone', 'pickup_location', 'drop_location')
