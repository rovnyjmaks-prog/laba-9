from django.urls import path

from . import views

urlpatterns = [
    path("", views.event_list, name="event_list"),
    path("event/<int:event_id>/", views.event_detail, name="event_detail"),
    path("bookings/", views.booking_list, name="booking_list"),
    path("bookings/cancel/<int:booking_id>/", views.cancel_booking, name="cancel_booking"),
]
