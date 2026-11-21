from django.conf import settings
from django.db import models


class GameCollection(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)


    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='collections'
    )

    games = models.ManyToManyField(
        'games.Game',
        related_name='collections',
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.name
