from django.contrib import admin
from properties.models import allproperties,Rooms,kitchen,Bathroom,Balcony,LivingArea
# Register your models here.
admin.site.register(allproperties)
admin.site.register(Rooms)
admin.site.register(kitchen)
admin.site.register(Bathroom)
admin.site.register(Balcony)
admin.site.register(LivingArea)
