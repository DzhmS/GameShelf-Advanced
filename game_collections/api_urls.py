from django.urls import path

from game_collections.api_views import CollectionListCreateAPIView

urlpatterns = [

    path('collections/', CollectionListCreateAPIView.as_view(), name='api-collection-list'),



]