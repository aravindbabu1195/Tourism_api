# forms.py
from django import forms
from .models import TouristDestination, DestinationImage
from django.forms import modelformset_factory

class TouristDestinationForm(forms.ModelForm):
    class Meta:
        model = TouristDestination
        fields = '__all__'

class DestinationImageForm(forms.ModelForm):
    class Meta:
        model = DestinationImage
        fields = ['image']

DestinationImageFormSet = modelformset_factory(
    DestinationImage,
    form=DestinationImageForm,
    extra=3, 
    can_delete=True
)

def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    for field in self.fields.values():
        field.widget.attrs.update({
            'class': 'form-control'
        })