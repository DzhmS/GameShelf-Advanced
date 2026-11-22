from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator, MinLengthValidator


class AppUser(AbstractUser):
    username = models.CharField(
        max_length=24,
        unique=True,
        validators=[
            MinLengthValidator(3),
            RegexValidator(
                regex=r'^[a-zA-Z0-9_.]+$',
                message='Username can contain only letters, numbers, underscores and dots.'
            ),
        ],
        help_text='3–24 characters. Letters, numbers, underscores and dots only.',
    )
    bio = models.TextField(max_length=500, blank=True)
    profile_picture = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.username
