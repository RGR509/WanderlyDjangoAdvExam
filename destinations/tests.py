from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Destination

User = get_user_model()


class DestinationModelTests(TestCase):

    def setUp(self):
        self.destination = Destination.objects.create(
            name='Test Mountain',
            description='A beautiful mountain destination.',
            location='Rila Mountains, Bulgaria',
            image_url='https://example.com/mountain.jpg',
            difficulty_level='EASY',
            distance=5,
            duration=3,
            category='MOUNTAIN'
        )

    def test_destination_is_created(self):
        self.assertEqual(Destination.objects.count(), 1)

    def test_destination_name_is_correct(self):
        self.assertEqual(self.destination.name, 'Test Mountain')

    def test_destination_string_representation(self):
        self.assertEqual(str(self.destination), 'Test Mountain')

    def test_destination_has_location(self):
        self.assertEqual(
            self.destination.location,
            'Rila Mountains, Bulgaria'
        )

    def test_destination_has_category(self):
        self.assertEqual(self.destination.category, 'MOUNTAIN')


class DestinationViewTests(TestCase):

    def setUp(self):
        self.destination = Destination.objects.create(
            name='Test Mountain',
            description='A beautiful mountain destination.',
            location='Rila Mountains, Bulgaria',
            image_url='https://example.com/mountain.jpg',
            difficulty_level='EASY',
            distance=5,
            duration=3,
            category='MOUNTAIN'
        )

        self.other_destination = Destination.objects.create(
            name='Test Lake',
            description='A beautiful lake destination.',
            location='Bulgaria',
            image_url='https://example.com/lake.jpg',
            difficulty_level='EASY',
            distance=2,
            duration=1,
            category='LAKES'
        )

        self.user = User.objects.create_user(
            username='testuser',
            password='TestPassword123!'
        )

    def test_destination_list_loads(self):
        response = self.client.get(reverse('destinations'))

        self.assertEqual(response.status_code, 200)

    def test_destination_list_contains_destinations(self):
        response = self.client.get(reverse('destinations'))

        self.assertContains(response, 'Test Mountain')
        self.assertContains(response, 'Test Lake')

    def test_destination_category_filter(self):
        response = self.client.get(
            reverse('destinations'),
            {'category': 'MOUNTAIN'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Mountain')
        self.assertNotContains(response, 'Test Lake')

    def test_destination_details_load(self):
        response = self.client.get(
            reverse(
                'destination_details',
                kwargs={'pk': self.destination.pk}
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Mountain')

    def test_nonexistent_destination_returns_404(self):
        response = self.client.get(
            reverse('destination_details', kwargs={'pk': 99999})
        )

        self.assertEqual(response.status_code, 404)

    def test_favourites_page_requires_login(self):
        response = self.client.get(reverse('favourite_destinations'))

        self.assertIn(response.status_code, [302, 401, 403])

    def test_user_can_open_favourites_page(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('favourite_destinations'))

        self.assertEqual(response.status_code, 200)

    def test_favourites_page_displays_saved_destinations(self):
        self.client.force_login(self.user)
        self.user.favourite_destinations.add(self.destination)

        response = self.client.get(reverse('favourite_destinations'))

        self.assertContains(response, 'Test Mountain')

    def test_favourite_relationship_can_be_removed(self):
        self.user.favourite_destinations.add(self.destination)
        self.user.favourite_destinations.remove(self.destination)

        self.assertFalse(
            self.user.favourite_destinations.filter(
                pk=self.destination.pk
            ).exists()
        )