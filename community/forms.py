
from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()


class TripInvitationForm(forms.Form):
    username = forms.CharField(
        label='Traveler username',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter a username...'
        })
    )

    def __init__(self, *args, trip, **kwargs):
        super().__init__(*args, **kwargs)
        self.trip = trip

    def clean_username(self):
        username = self.cleaned_data['username'].strip()

        try:
            invited_user = User.objects.get(username__iexact=username)
        except User.DoesNotExist:
            raise forms.ValidationError(
                'No user with this username exists.'
            )

        if invited_user.pk == self.trip.creator_id:
            raise forms.ValidationError(
                'You cannot invite yourself.'
            )

        if self.trip.travelers.filter(pk=invited_user.pk).exists():
            raise forms.ValidationError(
                'This user is already part of the trip.'
            )

        return username

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')

        if username:
            cleaned_data['invited_user'] = User.objects.get(
                username__iexact=username
            )

        return cleaned_data
