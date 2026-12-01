from django import forms

from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["customer_name", "email", "seats"]

    def __init__(self, *args, event=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.event = event
        self.fields["seats"].min_value = 1

    def clean_seats(self):
        seats = self.cleaned_data["seats"]
        if seats < 1:
            raise forms.ValidationError("Потрібно забронювати щонайменше 1 квиток.")
        if self.event is not None and seats > self.event.free_seats:
            raise forms.ValidationError(
                f"Недостатньо вільних місць. Доступно: {self.event.free_seats}."
            )
        return seats
