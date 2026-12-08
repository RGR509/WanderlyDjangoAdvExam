from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


class UserModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='TestPassword123!'
        )

    def test_user_is_created(self):
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(self.user.username, 'testuser')

    def test_user_password_is_hashed(self):
        self.assertNotEqual(self.user.password, 'TestPassword123!')
        self.assertTrue(self.user.check_password('TestPassword123!'))

    def test_user_string_representation(self):
        self.assertEqual(str(self.user), 'testuser')

    def test_user_default_availability(self):
        self.assertTrue(self.user.is_available)

    def test_user_can_have_favourite_destinations(self):
        from destinations.models import Destination

        destination = Destination.objects.create(
            name='Test Mountain',
            description='A beautiful mountain.',
            location='Bulgaria',
            image_url='https://example.com/mountain.jpg',
            difficulty_level='EASY',
            distance=5,
            duration=3,
            category='MOUNTAIN'
        )

        self.user.favourite_destinations.add(destination)

        self.assertIn(
            destination,
            self.user.favourite_destinations.all()
        )


class AccountViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='TestPassword123!'
        )

    def test_registration_page_loads(self):
        response = self.client.get(reverse('register'))

        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse('login'))

        self.assertEqual(response.status_code, 200)

    def test_empty_registration_does_not_create_user(self):
        initial_count = User.objects.count()

        response = self.client.post(reverse('register'), {})

        self.assertEqual(User.objects.count(), initial_count)
        self.assertEqual(response.status_code, 200)

    def test_user_can_log_in(self):
        logged_in = self.client.login(
            username='testuser',
            password='TestPassword123!'
        )

        self.assertTrue(logged_in)

    def test_invalid_login_is_rejected(self):
        logged_in = self.client.login(
            username='testuser',
            password='WrongPassword'
        )

        self.assertFalse(logged_in)

    def test_authenticated_user_can_open_profile(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse('profile', kwargs={'pk': self.user.pk})
        )

        self.assertEqual(response.status_code, 200)

    def test_profile_page_contains_username(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse('profile', kwargs={'pk': self.user.pk})
        )

        self.assertContains(response, 'testuser')

    def test_anonymous_user_cannot_open_profile_edit(self):
        response = self.client.get(reverse('profile_edit'))

        self.assertIn(response.status_code, [302, 401, 403])

    def test_authenticated_user_can_open_profile_edit(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('profile_edit'))

        self.assertEqual(response.status_code, 200)
