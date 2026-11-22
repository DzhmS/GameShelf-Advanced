
from django.conf import settings
from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Game(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    release_date = models.DateField()
    developer = models.CharField(max_length=50)
    publisher = models.CharField(max_length=50)


    genres = models.ManyToManyField('Genre', blank=True)
    platforms = models.ManyToManyField('platforms.Platform', blank=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='created_games',
        null=True,
        blank=True,
    )

    image = models.ImageField(
        upload_to='games/',
        blank=True,
        null=True,
    )

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title
