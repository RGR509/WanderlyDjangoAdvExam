from django.urls import path, include

from community.views import CancelTripInvitationView, RespondToTripInvitationView, MyTripInvitationsView, \
    SendTripInvitationView
from trips.views import *

urlpatterns = [
    path('', MyTripsView.as_view(), name='my_trips'),
    path('create/', CreateTripView.as_view(), name='create_trip'),
    path('<int:pk>/', TripDetailView.as_view(), name='trip_details'),
    path('<int:pk>/update/', UpdateTripView.as_view(), name='update_trip'),
    path('<int:pk>/delete/', DeleteTripView.as_view(), name='delete_trip'),
    path('<int:trip_id>/invite/', SendTripInvitationView.as_view(), name='send_trip_invitation'),

    path('my-invitations/', MyTripInvitationsView.as_view(),name='my_invitations'),

    path('invitations/<int:invitation_id>/<str:action>/', RespondToTripInvitationView.as_view(), name='respond_to_invitation'),

    path('invitations/<int:invitation_id>/cancel/', CancelTripInvitationView.as_view(), name='cancel_trip_invitation'),
]