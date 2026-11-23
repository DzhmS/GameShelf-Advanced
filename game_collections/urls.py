from django.urls import path

from .views import (
    CollectionListView,
    CollectionDetailView,
    CollectionCreateView,
    CollectionUpdateView,
    CollectionDeleteView,
)



urlpatterns = [
    path(
        '',
        CollectionListView.as_view(),
        name='collection-list'
    ),
    path(
        'create/',
        CollectionCreateView.as_view(),
        name='collection-create'
    ),
    path(
        '<int:pk>/',
        CollectionDetailView.as_view(),
        name='collection-detail'
    ),
    path(
        '<int:pk>/edit/',
        CollectionUpdateView.as_view(),
        name='collection-update'
    ),
    path(
        '<int:pk>/delete/',
        CollectionDeleteView.as_view(),
        name='collection-delete'
    ),
]
