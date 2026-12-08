from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import Group
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, DetailView, UpdateView, FormView

from accounts.forms import *

# Create your views here.

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = LoginForm
    redirect_authenticated_user = True

class RegisterView(CreateView):
    template_name = 'accounts/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        response = super().form_valid(form)

        travelers = Group.objects.get(name='Travelers')
        self.object.groups.add(travelers)

        login(self.request, self.object)

        return response

class ProfilePageView(DetailView):
    template_name = 'accounts/profile_page.html'
    model = User
    context_object_name = 'user_profile'

class EditProfileView(UpdateView):
    template_name = 'accounts/edit_profile.html'
    form_class = EditProfileForm

    def get_object(self):
        return self.request.user

    def get_success_url(self):
        return reverse('profile', kwargs={'pk': self.request.user.pk})

class CustomPasswordChangeView(PasswordChangeView):
    template_name = 'accounts/pass_change.html'

    def get_success_url(self):
        return reverse('profile', kwargs={'pk': self.request.user.pk})

class DeleteProfileView(LoginRequiredMixin, FormView):
    form_class = DeleteProfileForm
    template_name = 'accounts/delete_profile.html'
    model = User
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        user = self.request.user

        authenticated_user = authenticate(
            request=self.request,
            username=user.get_username(),
            password=form.cleaned_data['password']
        )

        if authenticated_user is None:
            form.add_error('password', 'The password you entered is incorrect.')
            return self.form_invalid(form)

        logout(self.request)
        user.delete()

        return redirect(self.success_url)