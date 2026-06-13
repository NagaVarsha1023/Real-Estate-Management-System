from django.contrib import admin
from accounts.models import Realtors,UserData,EnquiryForm
from properties.models import Visits
# Register your models here.
admin.site.register(UserData)
admin.site.register(Realtors)
admin.site.register(EnquiryForm)
admin.site.register(Visits)

