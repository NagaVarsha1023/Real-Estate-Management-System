from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class UserData(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    
    #Additonal Fields
    phone=models.BigIntegerField()
    house_no=models.IntegerField()
    street=models.CharField(max_length=100)
    landmark=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    zipcode=models.CharField(max_length=100)
    userpic=models.ImageField(upload_to='usrpic/',blank=True,null=True)

    def __str__(self):
        return self.user.username

class Realtors(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)

    #Additonal Fields
    phone=models.BigIntegerField()
    address = models.CharField(max_length=100)
    lic_no=models.CharField(max_length=100)
    lic_img = models.ImageField(upload_to='realtor/')
    is_approved = models.BooleanField(default=False)
    photo=models.ImageField(blank=True,null=True)

    def __str__(self):
        return self.user.username
    
class EnquiryForm(models.Model):
    name = models.CharField(max_length=100)
    phone = models.BigIntegerField()
    email = models.EmailField()
    address = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name