from django.urls import path

from .views import (
    GameListView,
    GameDetailView,
    GameCreateView,
    GameUpdateView,
    GameDeleteView,
    GenreListView,
    GenreDetailView,
    GenreCreateView,
    GenreUpdateView,
    GenreDeleteView,
)


urlpatterns = [
    path('', GameListView.as_view(), name='game-list'),

    path(
        'create/',
        GameCreateView.as_view(),
        name='game-create'
    ),

    path(
        '<int:pk>/',
        GameDetailView.as_view(),
        name='game-detail'
    ),

    path(
        '<int:pk>/edit/',
        GameUpdateView.as_view(),
        name='game-update'
    ),

    path(
        '<int:pk>/delete/',
        GameDeleteView.as_view(),
        name='game-delete'
    ),
    path(
        'genres/',
        GenreListView.as_view(),
        name='genre-list'
    ),
    path(
        'genres/create/',
        GenreCreateView.as_view(),
        name='genre-create'
    ),
    path(
        'genres/<int:pk>/',
        GenreDetailView.as_view(),
        name='genre-detail'
    ),
    path(
        'genres/<int:pk>/edit/',
        GenreUpdateView.as_view(),
        name='genre-update'
    ),

    path(
        'genres/<int:pk>/delete/',
        GenreDeleteView.as_view(),
        name='genre-delete'
    ),
]