from django import forms
from .models import Zone, Device
# from some_app.widgets import AutocompleteSelect

class ZoneForm(forms.ModelForm):
    class Meta:
        model = Zone
        fields = ['name', 'address']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
        }
    def __init__(self, *args, **kwargs):
        organization = kwargs.pop('organization', None)
        super().__init__(*args, **kwargs)

        if organization:
            self.fields['zone'].queryset = Zone.objects.filter(organization=organization)

class DeviceForm(forms.ModelForm):
    class Meta:
        model = Device
        fields = ['product', 'serial_number', 'zone']
        widgets = {
            'serial_number': forms.TextInput(attrs={'class': 'form-control'}),
        }   