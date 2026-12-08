from django import forms
from django.contrib.auth.forms import AuthenticationForm

from accounts.models import User


class LoginForm(AuthenticationForm):
    username = forms.CharField(label = 'Username', widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your username'}))
    password = forms.CharField(label = 'Password', widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Enter your password'}))

class RegisterForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'pfp', 'bio', 'home_country', 'travel_style', 'date_of_birth', 'travel_experience']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your username'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Enter your email'}),
            'password': forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Enter your password'}),
            'pfp': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'bio': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'Tell us about yourself'}),
            'home_country': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your home country'}),
            'travel_style': forms.Select(attrs={'class': 'form-input'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-input', 'placeholder': 'YYYY-MM-DD'}),
            'travel_experience': forms.Select(attrs={'class': 'form-input'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)

        # Hash the password before saving
        user.set_password(self.cleaned_data['password'])

        if commit:
            user.save()
            self.save_m2m()

        return user

class EditProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'is_available', 'pfp', 'bio', 'home_country', 'travel_style', 'date_of_birth',
                  'travel_experience']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your username'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Enter your email'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-input'}),
            'pfp': forms.FileInput(attrs={'class': 'form-input'}),
            'bio': forms.Textarea(attrs={'class': 'form-input', 'placeholder': 'Tell us about yourself'}),
            'home_country': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter your home country'}),
            'travel_style': forms.Select(attrs={'class': 'form-input'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-input', 'placeholder': 'YYYY-MM-DD'}),
            'travel_experience': forms.Select(attrs={'class': 'form-input'}),
        }

class DeleteProfileForm(forms.Form):
    password = forms.CharField(
        label='Confirm your password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your password'
        })
    )