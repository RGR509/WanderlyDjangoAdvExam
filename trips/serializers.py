from rest_framework import serializers
from trips.models import Trip
from destinations.models import Destination


class TripSerializer(serializers.ModelSerializer):

    destinations = serializers.PrimaryKeyRelatedField(
        queryset=Destination.objects.all(),
        many=True
    )

    travelers = serializers.PrimaryKeyRelatedField(
        many=True,
        read_only=True
    )

    class Meta:
        model = Trip
        fields = [
            'id',
            'title',
            'description',
            'travelers',
            'destinations',
            'start_date',
            'end_date',
            'created_at',
            'updated_at',
            'status',
            'is_public',
            'budget',
        ]

        read_only_fields = [
            'id',
            'travelers',
            'created_at',
            'updated_at',
        ]

    def validate(self, attrs):
        start_date = attrs.get(
            'start_date',
            getattr(self.instance, 'start_date', None)
        )

        end_date = attrs.get(
            'end_date',
            getattr(self.instance, 'end_date', None)
        )

        if start_date and end_date and end_date < start_date:
            raise serializers.ValidationError(
                'The end date cannot be before the start date.'
            )

        return attrs
