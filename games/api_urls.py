from django.urls import path

from games.api_views import GameListAPIView, GameDetailAPIView

urlpatterns = [
    path('games/', GameListAPIView.as_view(), name='api-game-list'),
    path('games/<int:pk>/', GameDetailAPIView.as_view(), name='api-game-detail')


]
