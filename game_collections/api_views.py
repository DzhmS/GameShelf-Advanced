from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated

from game_collections.models import GameCollection
from game_collections.serializers import GameCollectionSerializer

class CollectionListCreateAPIView(ListCreateAPIView):
    serializer_class = GameCollectionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return GameCollection.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

