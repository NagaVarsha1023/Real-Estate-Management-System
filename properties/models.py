from django.db import models
from accounts.models import Realtors
from django.contrib.auth.models import User
import uuid

# Create your models here.
TYPES = [
    ('BUY','buy'),
    ('SELL','sell'),
    ('RENTAL','rental'),
    ('LEASE','lease')
]

CATEGORIES = [
    ('1 STORY','1 story'),
    ('2 STORY','2 story'),
    ('3 STORY','3 story'),
    ('DUPLEX','duplex'),
    ('INDIVIDUAL','individual'),
    ('APARTMENT','apartment'),
]

STATUS =[
    ('pending','PENDING'),
    ('soldout','SOLDOUT')
]

class allproperties(models.Model):
    name = models.CharField(max_length=100)
    property_type = models.CharField(choices=TYPES)
    price = models.BigIntegerField()
    floors=models.IntegerField()
    category=models.CharField(choices=CATEGORIES)
    age=models.PositiveIntegerField()
    area=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    no_of_rooms=models.PositiveIntegerField()
    no_of_bathrooms=models.PositiveIntegerField()
    balcony = models.BooleanField(default=False)
    attached_bathroom = models.BooleanField(default=False)
    owner_name=models.CharField(max_length=100)
    property_image=models.ImageField(upload_to='userpic/',blank=True,null=True)
    realtor_name=models.ForeignKey(Realtors,related_name="realtors",on_delete=models.CASCADE)
    verdict = models.CharField(max_length=100,choices=STATUS,default="pending")
    is_advance_booked = models.BooleanField(default=False)
    def __str__(self):
        return self.name

class Rooms(models.Model):
    rproperty = models.ForeignKey(allproperties,related_name="rallproperties",on_delete=models.CASCADE)
    rooms_pics = models.ImageField(upload_to='rooms/',blank=True,null=True)


class kitchen(models.Model):
    kproperty = models.ForeignKey(allproperties,related_name="kallproperties",on_delete=models.CASCADE)
    kitchen_pics = models.ImageField(upload_to='kitchen/',blank=True,null=True)

class Bathroom(models.Model):
    baproperty = models.ForeignKey(allproperties,related_name="baallproperties",on_delete=models.CASCADE)
    Bathroom_pics = models.ImageField(upload_to='bathroom/',blank=True,null=True)

class Balcony(models.Model):
    bproperty = models.ForeignKey(allproperties,related_name="ballproperties",on_delete=models.CASCADE)
    Balcony_pics = models.ImageField(upload_to='balcony/',blank=True,null=True)

class LivingArea(models.Model):
    lproperty = models.ForeignKey(allproperties,related_name="lallproperties",on_delete=models.CASCADE)
    LivingArea_pics = models.ImageField(upload_to='livingarea/',blank=True,null=True)

class Visits(models.Model):
    property = models.ForeignKey(
        allproperties,
        on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    area = models.CharField(max_length=100)
    is_booked = models.BooleanField(default=False)
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return self.property.name


