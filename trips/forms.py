
from django import forms

from .models import Trip


class CreateTripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = [
            'title',
            'description',
            'travelers',
            'destinations',
            'start_date',
            'end_date',
            'status',
            'is_public',
            'budget',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter trip title',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-input form-textarea',
                'placeholder': 'Describe your trip...',
                'rows': 5,
            }),
            'travelers': forms.SelectMultiple(attrs={
                'class': 'form-input',
            }),
            'destinations': forms.SelectMultiple(attrs={
                'class': 'form-input',
            }),
            'start_date': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date',
            }),
            'end_date': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date',
            }),
            'status': forms.Select(attrs={
                'class': 'form-input',
            }),
            'is_public': forms.CheckboxInput(attrs={
                'class': 'form-checkbox',
            }),
            'budget': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter your budget',
                'min': '0',
                'step': '0.01',
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        budget = cleaned_data.get('budget')

        if start_date and end_date and end_date < start_date:
            self.add_error(
                'end_date',
                'The end date cannot be earlier than the start date.'
            )

        if budget is not None and budget < 0:
            self.add_error(
                'budget',
                'The budget cannot be negative.'
            )

        return cleaned_data
