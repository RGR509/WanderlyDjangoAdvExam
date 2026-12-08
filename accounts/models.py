from django.contrib.auth.models import AbstractUser
from django.db import models as m

# Create your models here.

class User(AbstractUser):
    class TravelStyleChoices(m.TextChoices):
        ADVENTURE = 'ADVENTURE', 'Adventure'
        CULTURAL = 'CULTURAL', 'Cultural'
        RELAXATION = 'RELAXATION', 'Relaxation'
        EXTREME = 'EXTREME', 'Extreme'
        LUXURY = 'LUXURY', 'Luxury'
        BUDGET = 'BUDGET', 'Budget'
        FAMILY = 'FAMILY', 'Family'
        SOLO = 'SOLO', 'Solo'

    class TravelExperienceChoices(m.TextChoices):
        BEGINNER = 'BEGINNER', 'Beginner'
        ADVANCED = 'ADVANCED', 'Advanced'
        EXPERT = 'EXPERT', 'Expert'

    pfp = m.ImageField(upload_to='profile_pictures/', null=True, blank=True)
    bio = m.TextField(max_length=200, blank=True, null=True)
    home_country = m.CharField(max_length=100, blank=True, null=True)
    travel_style = m.CharField(max_length=20, choices=TravelStyleChoices.choices, blank=True, null=True)
    date_of_birth = m.DateField(blank=True, null=True)
    travel_experience = m.CharField(max_length=20, blank=True, null=True, choices=TravelExperienceChoices.choices)
    is_available = m.BooleanField(default=True)
    favourite_destinations = m.ManyToManyField('destinations.Destination', related_name='favorites', blank=True)
    my_trips = m.ManyToManyField('trips.Trip', related_name='my_trips', blank=True)

    def __str__(self):
        return self.username