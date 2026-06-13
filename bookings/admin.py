from django.contrib import admin
from bookings.models import Bookings,AdvancePropertyBooking

# Register your models here.
admin.site.register(Bookings)
admin.site.register(AdvancePropertyBooking)
