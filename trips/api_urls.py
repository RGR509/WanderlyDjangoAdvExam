from django.urls import path
from trips.api_views import (
    TripListCreateAPIView,
    TripDetailAPIView,
)

urlpatterns = [
    path('', TripListCreateAPIView.as_view(), name='api_trips'),
    path('<int:pk>/', TripDetailAPIView.as_view(), name='api_trip_detail'),
]