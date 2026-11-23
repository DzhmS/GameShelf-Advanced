from datetime import date

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.test import TestCase
from django.urls import reverse

from games.models import Game
from .models import Review


User = get_user_model()


class ReviewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='review_owner',
            password='TestPass123!'
        )

        self.other_user = User.objects.create_user(
            username='review_other',
            password='TestPass123!'
        )

        self.game = Game.objects.create(
            title='Test Game',
            description='A game for testing.',
            release_date=date(2020, 1, 1),
            developer='Test Developer',
            publisher='Test Publisher'
        )

        self.review = Review.objects.create(
            game=self.game,
            author=self.user,
            rating=85,
            comment='Very good game.'
        )

    def test_review_author_is_set_automatically(self):
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse('review-create'),
            {
                'game': self.game.pk,
                'rating': 90,
                'comment': 'Excellent game experience.',
            }
        )

        self.assertRedirects(
            response,
            reverse('review-list')
        )

        self.assertTrue(
            Review.objects.filter(
                game=self.game,
                author=self.other_user,
                rating=90
            ).exists()
        )

    def test_user_cannot_edit_other_users_review(self):
        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse(
                'review-update',
                kwargs={'pk': self.review.pk}
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_moderator_can_edit_other_users_review(self):
        moderators, _ = Group.objects.get_or_create(
            name='Moderators'
        )

        permission = Permission.objects.get(
            codename='change_review',
            content_type__app_label='reviews'
        )

        moderators.permissions.add(permission)
        self.other_user.groups.add(moderators)

        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse(
                'review-update',
                kwargs={'pk': self.review.pk}
            )
        )

        self.assertEqual(response.status_code, 200)
