from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from unittest.mock import patch


User = get_user_model()


class AccountTests(TestCase):

    def test_successful_registration(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newplayer',
                'email': 'newplayer@example.com',
                'first_name': 'New',
                'last_name': 'Player',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            }
        )

        self.assertRedirects(
            response,
            reverse('login')
        )

        self.assertTrue(
            User.objects.filter(
                username='newplayer'
            ).exists()
        )

    def test_duplicate_email_is_rejected(self):
        User.objects.create_user(
            username='existinguser',
            email='player@example.com',
            password='StrongPass123!'
        )

        response = self.client.post(
            reverse('register'),
            {
                'username': 'anotherplayer',
                'email': 'player@example.com',
                'password1': 'StrongPass123!',
                'password2': 'StrongPass123!',
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertFormError(
            response.context['form'],
            'email',
            'A user with this email address already exists.'
        )

        self.assertFalse(
            User.objects.filter(
                username='anotherplayer'
            ).exists()
        )

    def test_profile_requires_login(self):
        response = self.client.get(
            reverse('profile-detail')
        )

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('profile-detail')}"
        )

    def test_registration_triggers_welcome_email(self):
        with patch('accounts.views.send_welcome_email_task.delay') as mocked_task:
            with self.captureOnCommitCallbacks(execute=True):
                response = self.client.post(
                    reverse('register'),
                    {
                        'username': 'celerytest',
                        'email': 'celerytest@example.com',
                        'first_name': 'Celery',
                        'last_name': 'Test',
                        'password1': 'StrongPass123!',
                        'password2': 'StrongPass123!',
                    }
                )

            self.assertRedirects(response, reverse('login'))
            mocked_task.assert_called_once_with('celerytest@example.com')
