from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from accounts.models import User
from community.forms import TripInvitationForm
from community.models import TripInvitation

from trips.models import Trip
from django.views.generic import ListView


# Create your views here.

class PublicTripsView(ListView):
    model = Trip
    template_name = 'community/public_trips.html'
    context_object_name = 'public_trips'

    def get_queryset(self):
        return Trip.objects.filter(is_public=True).prefetch_related(
            'travelers',
            'destinations'
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        for trip in context['public_trips']:
            trip.is_joined = (
                    self.request.user.is_authenticated
                    and any(
                traveler.pk == self.request.user.pk
                for traveler in trip.travelers.all()
            )
            )

        return context


class JoinTripView(LoginRequiredMixin, View):
    def post(self, request, trip_id):
        trip = get_object_or_404(Trip, pk=trip_id, is_public=True)

        # Add the user only if they haven't joined already.
        if not trip.travelers.filter(pk=request.user.pk).exists():
            trip.travelers.add(request.user)

        return redirect('public_trips')

class LeaveTripView(LoginRequiredMixin, View):
    def post(self, request, trip_id):
        trip = get_object_or_404(Trip, pk=trip_id, is_public=True)

        # Remove the current user from the trip.
        trip.travelers.remove(request.user)

        return redirect('public_trips')

class SuggestedUsersView(LoginRequiredMixin, ListView):
    model = User
    template_name = 'community/suggested_users.html'
    context_object_name = 'suggested_users'

class SendTripInvitationView(LoginRequiredMixin, View):

    def get_trip(self, trip_id):
        return get_object_or_404(
            Trip,
            pk=trip_id,
            creator=self.request.user
        )

    def get(self, request, trip_id):
        trip = self.get_trip(trip_id)

        form = TripInvitationForm(trip=trip)

        return render(request, 'trips/send_invitation.html', {
            'trip': trip,
            'form': form,
        })

    def post(self, request, trip_id):
        trip = self.get_trip(trip_id)
        form = TripInvitationForm(request.POST, trip=trip)

        if form.is_valid():
            invited_user = form.cleaned_data['invited_user']

            invitation, created = TripInvitation.objects.get_or_create(
                trip=trip,
                invited_user=invited_user,
                defaults={
                    'invited_by': request.user,
                    'status': TripInvitation.StatusChoices.PENDING,
                }
            )

            if not created:
                messages.info(
                    request,
                    'An invitation for this user already exists.'
                )
                return redirect('trip_details', pk=trip.pk)

            messages.success(
                request,
                f'Invitation sent to {invited_user.username}!'
            )
            return redirect('trip_details', pk=trip.pk)

        return render(request, 'trips/send_invitation.html', {
            'trip': trip,
            'form': form
        })


class MyTripInvitationsView(LoginRequiredMixin, ListView):
    model = TripInvitation
    template_name = 'trips/my_invitations.html'
    context_object_name = 'invitations'

    def get_queryset(self):
        return (
            TripInvitation.objects
            .filter(invited_user=self.request.user)
            .select_related('trip', 'invited_by', 'invited_user')
        )


class RespondToTripInvitationView(LoginRequiredMixin, View):

    def post(self, request, invitation_id, action):
        invitation = get_object_or_404(
            TripInvitation,
            pk=invitation_id,
            invited_user=request.user,
            status=TripInvitation.StatusChoices.PENDING
        )

        if action == 'accept':
            invitation.status = TripInvitation.StatusChoices.ACCEPTED
            invitation.save()
            invitation.trip.travelers.add(request.user)

            messages.success(
                request,
                f'You joined "{invitation.trip.title}".'
            )

        elif action == 'decline':
            invitation.status = TripInvitation.StatusChoices.DECLINED
            invitation.save()

            messages.info(request, 'Invitation declined.')

        else:
            messages.error(request, 'Invalid invitation action.')

        return redirect('my_invitations')


class CancelTripInvitationView(LoginRequiredMixin, View):

    def post(self, request, invitation_id):
        invitation = get_object_or_404(
            TripInvitation,
            pk=invitation_id,
            invited_by=request.user,
            status=TripInvitation.StatusChoices.PENDING
        )

        invitation.delete()

        messages.success(request, 'Invitation cancelled.')

        return redirect('trip_details', pk=invitation.trip_id)