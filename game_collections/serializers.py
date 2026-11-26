from rest_framework import serializers

from game_collections.models import GameCollection


class GameCollectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameCollection
        fields = ('id', 'name', 'description', 'games', 'created_at')