from django.db.models import Q
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)
from rest_framework.permissions import BasePermission, IsAuthenticatedOrReadOnly

from trips.models import Trip
from trips.serializers import TripSerializer


class IsTripTravelerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True

        return (
            request.user.is_authenticated
            and obj.travelers.filter(pk=request.user.pk).exists()
        )


class TripListCreateAPIView(ListCreateAPIView):
    serializer_class = TripSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Trip.objects.filter(
                Q(is_public=True) | Q(travelers=self.request.user)
            ).distinct()

        return Trip.objects.filter(is_public=True)

    def perform_create(self, serializer):
        trip = serializer.save()
        trip.travelers.add(self.request.user)


class TripDetailAPIView(RetrieveUpdateDestroyAPIView):
    serializer_class = TripSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsTripTravelerOrReadOnly,
    ]

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Trip.objects.filter(
                Q(is_public=True) | Q(travelers=self.request.user)
            ).distinct()

        return Trip.objects.filter(is_public=True)