from django.test import TestCase

# Create your tests here.

from datetime import date, timedelta
from django.urls import reverse
from django.contrib.auth import get_user_model

from trips.models import Trip

User = get_user_model()


class CommunityViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='traveler',
            password='TestPassword123!'
        )

        self.other_user = User.objects.create_user(
            username='othertraveler',
            password='TestPassword123!'
        )

        self.public_trip = Trip.objects.create(
            title='Public Mountain Trip',
            description='A public trip to the mountains.',
            start_date=date.today() + timedelta(days=10),
            end_date=date.today() + timedelta(days=12),
            is_public=True
        )

        self.private_trip = Trip.objects.create(
            title='Private Mountain Trip',
            description='A private trip to the mountains.',
            start_date=date.today() + timedelta(days=15),
            end_date=date.today() + timedelta(days=17),
            is_public=False
        )

        self.public_trip.travelers.add(self.other_user)
        self.private_trip.travelers.add(self.other_user)

    def test_public_trips_page_requires_login(self):
        response = self.client.get(reverse('public_trips'))

        self.assertIn(response.status_code, [302, 401, 403])

    def test_authenticated_user_can_open_public_trips(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('public_trips'))

        self.assertEqual(response.status_code, 200)

    def test_public_trips_page_displays_public_trips(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('public_trips'))

        self.assertContains(response, 'Public Mountain Trip')

    def test_public_trips_page_hides_private_trips(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('public_trips'))

        self.assertNotContains(response, 'Private Mountain Trip')

    def test_user_can_join_public_trip(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse(
                'join_trip',
                kwargs={'trip_id': self.public_trip.pk}
            )
        )

        self.public_trip.refresh_from_db()

        self.assertIn(self.user, self.public_trip.travelers.all())
        self.assertEqual(response.status_code, 302)

    def test_user_cannot_join_private_trip(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse(
                'join_trip',
                kwargs={'trip_id': self.private_trip.pk}
            )
        )

        self.private_trip.refresh_from_db()

        self.assertNotIn(self.user, self.private_trip.travelers.all())

    def test_user_cannot_join_same_trip_twice(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse(
                'join_trip',
                kwargs={'trip_id': self.public_trip.pk}
            )
        )

        self.client.post(
            reverse(
                'join_trip',
                kwargs={'trip_id': self.public_trip.pk}
            )
        )

        self.public_trip.refresh_from_db()

        self.assertEqual(
            self.public_trip.travelers.filter(pk=self.user.pk).count(),
            1
        )

    def test_anonymous_user_cannot_join_trip(self):
        response = self.client.post(
            reverse(
                'join_trip',
                kwargs={'trip_id': self.public_trip.pk}
            )
        )

        self.public_trip.refresh_from_db()

        self.assertNotIn(self.user, self.public_trip.travelers.all())
        self.assertIn(response.status_code, [302, 401, 403])

    def test_joining_nonexistent_trip_returns_404(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('join_trip', kwargs={'trip_id': 99999})
        )

        self.assertEqual(response.status_code, 404)

    def test_suggested_travelers_page_loads(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('suggested_users'))

        self.assertEqual(response.status_code, 200)

    def test_suggested_travelers_excludes_current_user(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('suggested_users'))

        suggested_users = response.context['suggested_users']

        self.assertNotIn(self.user, suggested_users)

    def test_suggested_travelers_displays_at_most_five_users(self):
        for number in range(10):
            User.objects.create_user(
                username=f'traveler{number}',
                password='TestPassword123!'
            )

        self.client.force_login(self.user)

        response = self.client.get(reverse('suggested_users'))

        suggested_users = response.context['suggested_users']

        self.assertLessEqual(len(suggested_users), 5)