from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from destinations.models import Destination
from .models import Review

User = get_user_model()


class ReviewModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='reviewer',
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

        self.review = Review.objects.create(
            user=self.user,
            destination=self.destination,
            rating=5,
            comment='An amazing destination!'
        )

    def test_review_is_created(self):
        self.assertEqual(Review.objects.count(), 1)

    def test_review_has_correct_rating(self):
        self.assertEqual(self.review.rating, 5)

    def test_review_has_correct_comment(self):
        self.assertEqual(
            self.review.comment,
            'An amazing destination!'
        )

    def test_review_is_connected_to_user(self):
        self.assertEqual(self.review.user, self.user)

    def test_review_is_connected_to_destination(self):
        self.assertEqual(self.review.destination, self.destination)

    def test_review_string_representation(self):
        self.assertEqual(
            str(self.review),
            'Review by reviewer for Test Mountain'
        )


class ReviewViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='reviewer',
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

    def test_anonymous_user_cannot_submit_review(self):
        response = self.client.post(
            reverse(
                'create_review',
                kwargs={'destination_id': self.destination.pk}
            ),
            {
                'rating': 5,
                'comment': 'Great destination!'
            }
        )

        self.assertIn(response.status_code, [302, 401, 403])
        self.assertEqual(Review.objects.count(), 0)

    def test_authenticated_user_can_submit_review(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse(
                'create_review',
                kwargs={'destination_id': self.destination.pk}
            ),
            {
                'rating': 5,
                'comment': 'Great destination!'
            }
        )

        self.assertEqual(Review.objects.count(), 1)

        review = Review.objects.first()

        self.assertEqual(review.user, self.user)
        self.assertEqual(review.destination, self.destination)
        self.assertEqual(review.rating, 5)

    def test_review_with_empty_comment_is_rejected(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse(
                'create_review',
                kwargs={'destination_id': self.destination.pk}
            ),
            {
                'rating': 5,
                'comment': ''
            }
        )

        self.assertEqual(Review.objects.count(), 0)

    def test_review_with_invalid_rating_is_rejected(self):
        self.client.force_login(self.user)

        self.client.post(
            reverse(
                'create_review',
                kwargs={'destination_id': self.destination.pk}
            ),
            {
                'rating': 10,
                'comment': 'Great destination!'
            }
        )

        self.assertEqual(Review.objects.count(), 0)

    def test_review_for_nonexistent_destination_returns_404(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('create_review', kwargs={'destination_id': 99999}),
            {
                'rating': 5,
                'comment': 'Great destination!'
            }
        )

        self.assertEqual(response.status_code, 404)