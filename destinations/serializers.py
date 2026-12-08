from rest_framework import serializers
from destinations.models import Destination


class DestinationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Destination
        fields = [
            'id',
            'name',
            'description',
            'location',
            'image_url',
            'difficulty_level',
            'distance',
            'duration',
            'category',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]
