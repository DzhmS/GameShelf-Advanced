from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import GameCollection


User = get_user_model()


class GameCollectionTests(TestCase):

    def setUp(self):
        self.owner = User.objects.create_user(
            username='owner_test',
            password='TestPass123!'
        )

        self.other_user = User.objects.create_user(
            username='other_test',
            password='TestPass123!'
        )

        self.collection = GameCollection.objects.create(
            name='Wishlist',
            description='Games I want to play.',
            user=self.owner
        )

    def test_guest_is_redirected_to_login(self):
        response = self.client.get(
            reverse('collection-list')
        )

        self.assertEqual(response.status_code, 302)

    def test_user_can_create_collection(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse('collection-create'),
            {
                'name': 'Favorites',
                'description': 'My favorite games.',
                'games': [],
            }
        )

        self.assertRedirects(
            response,
            reverse('collection-list')
        )

        self.assertTrue(
            GameCollection.objects.filter(
                name='Favorites',
                user=self.owner
            ).exists()
        )

    def test_user_sees_only_own_collections(self):
        GameCollection.objects.create(
            name='Completed',
            user=self.other_user
        )

        self.client.force_login(self.owner)

        response = self.client.get(
            reverse('collection-list')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context['collections'].count(),
            1
        )
        self.assertEqual(
            response.context['collections'].first(),
            self.collection
        )

    def test_duplicate_name_is_rejected(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse('collection-create'),
            {
                'name': 'wishlist',
                'description': '',
                'games': [],
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFormError(
            response.context['form'],
            'name',
            'You already have a collection with this name.'
        )

    def test_other_user_cannot_view_collection(self):
        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse(
                'collection-detail',
                kwargs={'pk': self.collection.pk}
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_other_user_cannot_edit_collection(self):
        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse(
                'collection-update',
                kwargs={'pk': self.collection.pk}
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_other_user_cannot_delete_collection(self):
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse(
                'collection-delete',
                kwargs={'pk': self.collection.pk}
            )
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            GameCollection.objects.filter(
                pk=self.collection.pk
            ).exists()
        )

    def test_get_request_does_not_delete_collection(self):
        self.client.force_login(self.owner)

        response = self.client.get(
            reverse(
                'collection-delete',
                kwargs={'pk': self.collection.pk}
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            GameCollection.objects.filter(
                pk=self.collection.pk
            ).exists()
        )

    def test_owner_can_delete_collection(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse(
                'collection-delete',
                kwargs={'pk': self.collection.pk}
            )
        )

        self.assertRedirects(
            response,
            reverse('collection-list')
        )

        self.assertFalse(
            GameCollection.objects.filter(
                pk=self.collection.pk
            ).exists()
        )
