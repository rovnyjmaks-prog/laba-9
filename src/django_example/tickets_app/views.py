from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import BookingForm
from .models import Booking, Event


def event_list(request):
    events = Event.objects.all()
    return render(request, "tickets_app/event_list.html", {"events": events})


def event_detail(request, event_id):
    if request.method == "POST":
        # Блокуємо запис заходу, щоб два клієнти не забронювали одні й ті самі місця.
        with transaction.atomic():
            event = get_object_or_404(Event.objects.select_for_update(), pk=event_id)
            form = BookingForm(request.POST, event=event)
            if form.is_valid():
                booking = form.save(commit=False)
                booking.event = event
                booking.save()
                messages.success(
                    request, f"Бронювання створено: {booking.seats} кв. на «{event.title}»."
                )
                return redirect("booking_list")
    else:
        event = get_object_or_404(Event, pk=event_id)
        form = BookingForm(event=event)
    return render(request, "tickets_app/event_detail.html", {"event": event, "form": form})


def booking_list(request):
    bookings = Booking.objects.select_related("event")
    return render(request, "tickets_app/booking_list.html", {"bookings": bookings})


@require_POST
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    booking.delete()
    messages.info(request, "Бронювання скасовано.")
    return redirect("booking_list")
