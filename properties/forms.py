from django import forms
from properties.models import allproperties

class propertiesForm(forms.ModelForm):
    class Meta:
        model = allproperties
        exclude = ['realtor_name']

class propertyForm(forms.ModelForm):
    class Meta:
        model = allproperties
        exclude = ['realtor_name']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
            #  Make fields non-editable
        self.fields['area'].disabled = True
        self.fields['city'].disabled = True
        self.fields['age'].disabled = True

        