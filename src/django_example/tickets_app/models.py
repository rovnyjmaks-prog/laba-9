from django.db import models
from django.db.models import Sum


class Event(models.Model):
    """Захід (концерт, вистава, сеанс), на який можна забронювати квитки."""

    title = models.CharField("Назва", max_length=200)
    venue = models.CharField("Місце проведення", max_length=200)
    starts_at = models.DateTimeField("Дата і час початку")
    price = models.DecimalField("Ціна квитка", max_digits=8, decimal_places=2)
    total_seats = models.PositiveIntegerField("Усього місць")

    class Meta:
        ordering = ["starts_at"]

    def __str__(self):
        return f"{self.title} ({self.starts_at:%d.%m.%Y %H:%M})"

    @property
    def booked_seats(self):
        result = self.bookings.aggregate(total=Sum("seats"))["total"]
        return result or 0

    @property
    def free_seats(self):
        return max(self.total_seats - self.booked_seats, 0)


class Booking(models.Model):
    """Бронювання квитків клієнтом на певний захід."""

    event = models.ForeignKey(
        Event, on_delete=models.CASCADE, related_name="bookings", verbose_name="Захід"
    )
    customer_name = models.CharField("Ім'я клієнта", max_length=100)
    email = models.EmailField("Email")
    seats = models.PositiveIntegerField("Кількість квитків", default=1)
    created_at = models.DateTimeField("Дата бронювання", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.customer_name}: {self.seats} кв. на «{self.event.title}»"

    @property
    def total_price(self):
        return self.seats * self.event.price
