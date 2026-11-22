from django.urls import path

from .views import (
    PlatformListView,
    PlatformDetailView,
    PlatformCreateView,
    PlatformUpdateView,
    PlatformDeleteView,
)

urlpatterns = [
    path(
        '',
        PlatformListView.as_view(),
        name='platform-list'
    ),
    path(
        'create/',
        PlatformCreateView.as_view(),
        name='platform-create'
    ),
    path(
        '<int:pk>/',
        PlatformDetailView.as_view(),
        name='platform-detail'
    ),
    path(
        '<int:pk>/edit/',
        PlatformUpdateView.as_view(),
        name='platform-update'
    ),
    path(
        '<int:pk>/delete/',
        PlatformDeleteView.as_view(),
        name='platform-delete'
    ),
]
