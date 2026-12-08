from django.urls import path
from destinations.api_views import (
    DestinationListCreateAPIView,
    DestinationDetailAPIView,
)

urlpatterns = [
    path('', DestinationListCreateAPIView.as_view(), name='api_destinations'),
    path('<int:pk>/', DestinationDetailAPIView.as_view(), name='api_destination_detail'),
]