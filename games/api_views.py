from rest_framework.generics import ListAPIView, RetrieveAPIView

from games.models import Game
from games.serializers import GameSerializer


class GameListAPIView(ListAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer

class GameDetailAPIView(RetrieveAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer