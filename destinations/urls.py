from django.urls import path, include
from destinations.views import *

urlpatterns = [
    path('', DestinationListView.as_view(), name='destinations'),
    path('<int:pk>/', DestinationDetailView.as_view(), name='destination_details'),
    path('favourites/', FavouriteDestinationsView.as_view(), name='favourite_destinations'),
    path('<int:pk>/favourites/toggle/', toggle_favourite, name='toggle_favourite'),
    path('<int:pk>/delete/', DeleteDestinationView.as_view(), name='delete_destination'),
    path('create/', CreateDestinationView.as_view(), name='create_destination'),
    path('<int:pk>/update/', UpdateDestinationView.as_view(), name='update_destination')
]