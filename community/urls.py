from django.urls import path

from community.views import *

urlpatterns = [
    path('join-trip/<int:trip_id>/', JoinTripView.as_view(), name='join_trip'),
    path('leave-trip/<int:trip_id>/', LeaveTripView.as_view(), name='leave_trip'),
    path('public-trips/', PublicTripsView.as_view(), name='public_trips'),
    path('suggested-users/', SuggestedUsersView.as_view(), name='suggested_users'),
]