from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


User = get_user_model()


class PlatformPermissionTests(TestCase):

    def test_regular_user_cannot_create_platform(self):
        user = User.objects.create_user(
            username='regular_platform_user',
            password='TestPass123!'
        )

        self.client.force_login(user)

        response = self.client.get(
            reverse('platform-create')
        )

        self.assertEqual(response.status_code, 403)
