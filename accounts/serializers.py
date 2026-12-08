from rest_framework import serializers
from accounts.models import User
from destinations.models import Destination


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    favourite_destinations = serializers.PrimaryKeyRelatedField(
        queryset=Destination.objects.all(),
        many=True,
        required=False
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'first_name',
            'last_name',
            'pfp',
            'bio',
            'home_country',
            'travel_style',
            'travel_experience',
            'is_available',
            'favourite_destinations',
        ]
        read_only_fields = ['id']

    def create(self, validated_data):
        favourite_destinations = validated_data.pop(
            'favourite_destinations', []
        )

        password = validated_data.pop('password')

        user = User(**validated_data)
        user.set_password(password)
        user.save()

        user.favourite_destinations.set(favourite_destinations)

        return user

    def update(self, instance, validated_data):
        favourite_destinations = validated_data.pop(
            'favourite_destinations', None
        )

        password = validated_data.pop('password', None)

        for attribute, value in validated_data.items():
            setattr(instance, attribute, value)

        if password:
            instance.set_password(password)

        instance.save()

        if favourite_destinations is not None:
            instance.favourite_destinations.set(
                favourite_destinations
            )

        return instance

class PublicUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'pfp',
            'bio',
            'home_country',
            'travel_style',
            'travel_experience',
            'is_available',
        ]
        read_only_fields = fields

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user