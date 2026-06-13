from django import forms
from django.contrib.auth.models import User
from accounts.models import UserData,Realtors,EnquiryForm
from django_recaptcha.fields import ReCaptchaField

class UserForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model=User
        #fields="__all__"
        fields=['username','email','password']
        
class UserProfileForm(forms.ModelForm):
    class Meta:
        model=UserData
        fields=['phone','house_no','street','landmark','city','state','zipcode','userpic']
    captcha = ReCaptchaField()

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username','email']

class UserUpdateProfileForm(forms.ModelForm):
    class Meta:
        model = UserData
        fields=['phone','house_no','street','landmark','city','state','zipcode','userpic']

class RealtorForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username','email','password']

class RealtorProfileForm(forms.ModelForm):
    class Meta:
        model = Realtors
        fields = ['phone','address','lic_no','lic_img','photo']
        
class Enquiry_Form(forms.ModelForm):
    class Meta:
        model = EnquiryForm
        fields = '__all__'

class RealtorUpdateForm(forms.ModelForm):
    class Meta:
        model = Realtors
        fields = ['phone','address','lic_no','lic_img','photo']