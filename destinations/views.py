from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, ListView, DetailView, DeleteView, UpdateView

from destinations.forms import *
from reviews.forms import ReviewForm
from destinations.models import Destination


# Create your views here.

class DestinationListView(ListView):
    model = Destination
    context_object_name = 'destinations'
    template_name = 'destinations/destination_list.html'
    ordering = ['name']

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.GET.get('category')

        if category:
            queryset = queryset.filter(category=category)

        return queryset

class DestinationDetailView(DetailView):
    model = Destination
    context_object_name = 'destination'
    template_name = 'destinations/destination_details.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.user.is_authenticated:
            context['is_favourite'] = (
                self.request.user.favourite_destinations.filter(
                    pk=self.object.pk
                ).exists()
            )
        else:
            context['is_favourite'] = False

        context['review_form'] = ReviewForm()
        context['reviews'] = self.object.reviews.all().order_by('-created_at')

        return context

class FavouriteDestinationsView(ListView):
    model = Destination
    template_name = 'destinations/favourite_destinations.html'
    context_object_name = 'destinations'

    def get_queryset(self):
        return self.request.user.favourite_destinations.all()


@login_required
@require_POST
def toggle_favourite(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    user = request.user

    if user.favourite_destinations.filter(pk=destination.pk).exists():
        user.favourite_destinations.remove(destination)
    else:
        user.favourite_destinations.add(destination)

    next_page = request.POST.get('next')

    if next_page == 'favourites':
        return redirect('favourite_destinations')

    return redirect('destination_details', pk=destination.pk)


class DeleteDestinationView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    DeleteView
):
    model = Destination
    template_name = 'destinations/delete_destination.html'
    context_object_name = 'destination'
    permission_required = 'destinations.can_delete_destination'
    raise_exception = True
    success_url = reverse_lazy('destinations')

class CreateDestinationView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    CreateView
):
    model = Destination
    form_class = CreateDestinationForm
    template_name = 'destinations/create_destination.html'
    permission_required = 'destinations.can_delete_destination'
    raise_exception = True
    success_url = reverse_lazy('destinations')

class UpdateDestinationView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UpdateView
):
    model = Destination
    form_class = CreateDestinationForm
    template_name = 'destinations/update_destination.html'
    context_object_name = 'destination'
    permission_required = 'destinations.can_delete_destination'
    raise_exception = True
    success_url = reverse_lazy('destinations')
