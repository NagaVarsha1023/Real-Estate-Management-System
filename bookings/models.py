from django.db import models
from django.contrib.auth.models import User
from properties.models import allproperties
import uuid

# Create your models here.
class Bookings(models.Model):
    bookingid = models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
    property = models.ForeignKey(allproperties,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    owner_name = models.CharField(max_length=100)
    area = models.CharField(max_length=100)
    rent = models.BigIntegerField()
    advance_amount = models.BigIntegerField()
    token_advance = models.BigIntegerField()
    is_booked = models.BooleanField(default=False)
    booking_date=models.DateField(auto_now_add=True,null=True,blank=True)
    booking_time=models.TimeField(auto_now_add=True,null=True,blank=True)

    def __str__(self):
        return str(self.bookingid) + "  " + self.property.name
    
class AdvancePropertyBooking(models.Model):
    booking_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    property = models.ForeignKey(
        allproperties,
        on_delete=models.CASCADE
    )

    owner_name = models.CharField(max_length=100)

    property_type = models.CharField(max_length=100)

    area = models.CharField(max_length=100)

    property_age = models.IntegerField()

    property_price = models.BigIntegerField()

    realtor_charge = models.BigIntegerField()

    advance_amount = models.BigIntegerField()

    booking_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.property.name}"
