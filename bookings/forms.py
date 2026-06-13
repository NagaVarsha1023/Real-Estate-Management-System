from django import forms
from bookings.models import Bookings

class bookingForm(forms.ModelForm):
    class Meta:
        model = Bookings
        fields = "__all__"