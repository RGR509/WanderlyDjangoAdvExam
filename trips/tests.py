from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from destinations.models import Destination
from .models import Trip

User = get_user_model()


class TripModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='traveler',
            password='TestPassword123!'
        )

        self.destination = Destination.objects.create(
            name='Test Mountain',
            description='A beautiful mountain destination.',
            location='Bulgaria',
            image_url='https://example.com/mountain.jpg',
            difficulty_level='EASY',
            distance=5,
            duration=3,
            category='MOUNTAIN'
        )

        self.trip = Trip.objects.create(
            title='Mountain Adventure',
            description='A trip to the mountains.',
            start_date=date.today() + timedelta(days=10),
            end_date=date.today() + timedelta(days=12),
            is_public=True
        )

        self.trip.travelers.add(self.user)
        self.trip.destinations.add(self.destination)

    def test_trip_is_created(self):
        self.assertEqual(Trip.objects.count(), 1)

    def test_trip_has_correct_title(self):
        self.assertEqual(self.trip.title, 'Mountain Adventure')

    def test_trip_has_correct_description(self):
        self.assertEqual(
            self.trip.description,
            'A trip to the mountains.'
        )

    def test_trip_has_traveler(self):
        self.assertIn(self.user, self.trip.travelers.all())

    def test_trip_has_destination(self):
        self.assertIn(self.destination, self.trip.destinations.all())

    def test_trip_can_have_multiple_travelers(self):
        second_user = User.objects.create_user(
            username='secondtraveler',
            password='TestPassword123!'
        )

        self.trip.travelers.add(second_user)

        self.assertEqual(self.trip.travelers.count(), 2)

    def test_trip_can_have_multiple_destinations(self):
        second_destination = Destination.objects.create(
            name='Test Lake',
            description='A beautiful lake.',
            location='Bulgaria',
            image_url='https://example.com/lake.jpg',
            difficulty_level='EASY',
            distance=2,
            duration=1,
            category='LAKES'
        )

        self.trip.destinations.add(second_destination)

        self.assertEqual(self.trip.destinations.count(), 2)


class TripViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='traveler',
            password='TestPassword123!'
        )

        self.destination = Destination.objects.create(
            name='Test Mountain',
            description='A beautiful mountain destination.',
            location='Bulgaria',
            image_url='https://example.com/mountain.jpg',
            difficulty_level='EASY',
            distance=5,
            duration=3,
            category='MOUNTAIN'
        )

        self.trip = Trip.objects.create(
            title='Mountain Adventure',
            description='A trip to the mountains.',
            start_date=date.today() + timedelta(days=10),
            end_date=date.today() + timedelta(days=12),
            is_public=True
        )

        self.trip.travelers.add(self.user)
        self.trip.destinations.add(self.destination)

    def test_create_trip_page_requires_login(self):
        response = self.client.get(reverse('create_trip'))

        self.assertIn(response.status_code, [302, 401, 403])

    def test_authenticated_user_can_open_create_trip_page(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('create_trip'))

        self.assertEqual(response.status_code, 200)

    def test_my_trips_page_requires_login(self):
        response = self.client.get(reverse('my_trips'))

        self.assertIn(response.status_code, [302, 401, 403])

    def test_user_can_open_my_trips_page(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('my_trips'))

        self.assertEqual(response.status_code, 200)

    def test_my_trips_displays_user_trips(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('my_trips'))

        self.assertContains(response, 'Mountain Adventure')

    def test_trip_details_load(self):
        response = self.client.get(
            reverse('trip_details', kwargs={'pk': self.trip.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Mountain Adventure')

    def test_nonexistent_trip_returns_404(self):
        response = self.client.get(
            reverse('trip_details', kwargs={'pk': 99999})
        )

        self.assertEqual(response.status_code, 404)