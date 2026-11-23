from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.test import TestCase
from django.urls import reverse

from .models import Game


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
