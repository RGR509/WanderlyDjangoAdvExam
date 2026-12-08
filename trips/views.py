from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, FormView, CreateView, DetailView, UpdateView, DeleteView

from trips.forms import CreateTripForm
from trips.models import Trip


# Create your views here.

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class MyTripsView(LoginRequiredMixin, ListView):
    template_name = 'trips/my_trips.html'
    context_object_name = 'trips'
    model = Trip

    def get_queryset(self):
        return self.request.user.trips.all().order_by('start_date')


class CreateTripView(LoginRequiredMixin, CreateView):
    template_name = 'trips/create_trip.html'
    model = Trip
    form_class = CreateTripForm
    success_url = reverse_lazy('my_trips')

    def form_valid(self, form):
        form.instance.creator = self.request.user
        response = super().form_valid(form)

        self.object.travelers.add(self.request.user)

        return response

class TripDetailView(DetailView):
    template_name = 'trips/trip_details.html'
    context_object_name = 'trip'
    model = Trip

class TripCreatorRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    raise_exception = True

    def test_func(self):
        trip = self.get_object()
        return trip.creator_id == self.request.user.pk


class UpdateTripView(TripCreatorRequiredMixin, UpdateView):
    model = Trip
    form_class = CreateTripForm
    template_name = 'trips/update_trip.html'
    context_object_name = 'trip'
    success_url = reverse_lazy('my_trips')


class DeleteTripView(TripCreatorRequiredMixin, DeleteView):
    model = Trip
    template_name = 'trips/delete_trip.html'
    context_object_name = 'trip'
    success_url = reverse_lazy('my_trips')

