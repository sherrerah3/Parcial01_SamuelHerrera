from django import forms
from .models import Flight

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ['name', 'type', 'price']
        widgets = {
            'type': forms.Select(choices=Flight.TYPE_CHOICES)
        }

    # Validar nombre
    def clean_name(self):
        n = self.cleaned_data['name'].strip()
        if len(n) < 3:
            raise forms.ValidationError("El nombre debe tener al menos 3 caracteres.")
        return n
