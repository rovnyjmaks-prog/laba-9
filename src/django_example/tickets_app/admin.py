from django.contrib import admin

from .models import Booking, Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "venue", "starts_at", "price", "total_seats")
    search_fields = ("title", "venue")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "email", "event", "seats", "created_at")
    list_filter = ("event",)
    search_fields = ("customer_name", "email")
