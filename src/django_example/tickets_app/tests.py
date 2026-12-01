from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Booking, Event


class TicketsTests(TestCase):
    def setUp(self):
        self.event = Event.objects.create(
            title="Концерт",
            venue="Палац Україна",
            starts_at=timezone.now() + timedelta(days=7),
            price=500,
            total_seats=10,
        )
        self.url = reverse("event_detail", args=[self.event.pk])

    def test_event_list_page(self):
        response = self.client.get(reverse("event_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Концерт")

    def test_successful_booking(self):
        data = {"customer_name": "Іван", "email": "ivan@example.com", "seats": 3}
        response = self.client.post(self.url, data)
        self.assertRedirects(response, reverse("booking_list"))
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(self.event.free_seats, 7)

    def test_overbooking_rejected(self):
        data = {"customer_name": "Іван", "email": "ivan@example.com", "seats": 11}
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Booking.objects.count(), 0)

    def test_zero_seats_rejected(self):
        data = {"customer_name": "Іван", "email": "ivan@example.com", "seats": 0}
        self.client.post(self.url, data)
        self.assertEqual(Booking.objects.count(), 0)

    def test_cancel_booking_frees_seats(self):
        booking = Booking.objects.create(
            event=self.event, customer_name="Олена", email="o@example.com", seats=4
        )
        self.assertEqual(self.event.free_seats, 6)
        self.client.post(reverse("cancel_booking", args=[booking.pk]))
        self.assertEqual(Booking.objects.count(), 0)
        self.assertEqual(self.event.free_seats, 10)
