from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.test import TestCase
from django.urls import reverse

from .models import Game

from rest_framework.test import APITestCase
from rest_framework import status
from datetime import date

from .forms import GameForm

User = get_user_model()


class GamePermissionTests(TestCase):

    def setUp(self):
        self.regular_user = User.objects.create_user(
            username='regular_test',
            password='TestPass123!'
        )

        self.editor = User.objects.create_user(
            username='editor_test',
            password='TestPass123!'
        )

        editors = Group.objects.create(name='Editors')

        permission = Permission.objects.get(
            codename='add_game',
            content_type__app_label='games'
        )

        editors.permissions.add(permission)
        self.editor.groups.add(editors)

    def test_regular_user_cannot_create_game(self):
        self.client.force_login(self.regular_user)

        response = self.client.get(
            reverse('game-create')
        )

        self.assertEqual(response.status_code, 403)

    def test_editor_can_create_game(self):
        self.client.force_login(self.editor)

        response = self.client.post(
            reverse('game-create'),
            {
                'title': 'Test RPG',
                'description': 'A test role-playing game.',
                'release_date': '2020-01-01',
                'developer': 'Test Studio',
                'publisher': 'Test Publisher',
                'genres': [],
                'platforms': [],
            }
        )

        self.assertRedirects(
            response,
            reverse('game-list')
        )

        game = Game.objects.get(title='Test RPG')

        self.assertEqual(
            game.created_by,
            self.editor
        )

    def test_editor_cannot_update_another_users_game(self):
        permission = Permission.objects.get(
            codename='change_game',
            content_type__app_label='games',
        )
        self.editor.user_permissions.add(permission)

        game = Game.objects.create(
            title='Test Game',
            description='Test description',
            release_date=date(2011, 1, 1),
            developer='Test Developer',
            publisher='Test Publisher',
            created_by=self.regular_user,
        )

        self.client.force_login(self.editor)

        response = self.client.get(
            reverse('game-update', kwargs={'pk': game.pk})
        )

        self.assertEqual(response.status_code, 404)

    def test_editor_cannot_update_nonexistent_game(self):
        self.editor.user_permissions.add(
            Permission.objects.get(
                codename='change_game',
                content_type__app_label='games',
            )
        )
        self.client.force_login(self.editor)

        response = self.client.get(
            reverse("game-update", kwargs={"pk": 999999})
        )

        self.assertEqual(response.status_code, 404)




class GameAPITests(APITestCase):
    def setUp(self):
        self.game = Game.objects.create(
            title="Test Game",
            description="Test description",
            release_date=date(2011, 1, 1),
            developer="Test Developer",
            publisher="Test Publisher",
        )

    def test_game_list_api(self):
        response = self.client.get('/api/games/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_game_detail_api(self):
        response = self.client.get(f'/api/games/{self.game.pk}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], self.game.title)

    def test_nonexistent_game_api(self):
        response = self.client.get('/api/games/999999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)



class GameFormTests(TestCase):
    def test_game_form_rejects_release_date_before_1970(self):
        form_data = {
            'title': 'Test RPG',
            'description': 'A test role-playing game.',
            'release_date': '1969-12-31',
            'developer': 'Test Studio',
            'publisher': 'Test Publisher',
            'genres': [],
            'platforms': [],
        }

        form = GameForm(data=form_data)

        self.assertFalse(form.is_valid())
        self.assertIn('release_date', form.errors)

    def test_game_form_accepts_release_date_1970(self):
        form_data = {
            'title': 'Test RPG',
            'description': 'A test role-playing game.',
            'release_date': '1970-01-01',
            'developer': 'Test Studio',
            'publisher': 'Test Publisher',
            'genres': [],
            'platforms': [],
        }

        form = GameForm(data=form_data)

        self.assertTrue(form.is_valid(), form.errors)



