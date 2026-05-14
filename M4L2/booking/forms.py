from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["room", "start_time","end_time"]
        widgets = {
            "start_time":forms.DateInput(attrs={"type":"date"}),
            "end_time":forms.DateInput(attrs={"type":"date"}),
        }