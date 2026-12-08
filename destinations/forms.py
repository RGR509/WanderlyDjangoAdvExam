
from django import forms

from .models import Destination


class CreateDestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = [
            'name',
            'description',
            'location',
            'image_url',
            'difficulty_level',
            'distance',
            'duration',
            'category',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter destination name',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-input form-textarea',
                'placeholder': 'Describe this destination...',
                'rows': 5,
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. Rila Mountains, Bulgaria',
            }),
            'image_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://example.com/image.jpg',
            }),
            'difficulty_level': forms.Select(attrs={
                'class': 'form-input',
            }),
            'distance': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Distance in kilometers',
                'step': '0.1',
                'min': '0',
            }),
            'duration': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Duration in hours',
                'step': '0.1',
                'min': '0',
            }),
            'category': forms.Select(attrs={
                'class': 'form-input',
            }),
        }

    def clean_distance(self):
        distance = self.cleaned_data['distance']
        if distance < 0:
            raise forms.ValidationError('Distance cannot be negative.')
        return distance

    def clean_duration(self):
        duration = self.cleaned_data['duration']
        if duration < 0:
            raise forms.ValidationError('Duration cannot be negative.')
        return duration

