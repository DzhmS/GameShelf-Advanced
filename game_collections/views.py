from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .forms import GameCollectionForm
from .models import GameCollection





class CollectionListView(LoginRequiredMixin, ListView):
    model = GameCollection
    template_name = 'game_collections/collection_list.html'
    context_object_name = 'collections'

    def get_queryset(self):
        return GameCollection.objects.filter(
            user=self.request.user
        ).prefetch_related('games')





class CollectionDetailView(LoginRequiredMixin, DetailView):
    model = GameCollection
    template_name = 'game_collections/collection_detail.html'
    context_object_name = 'collection'

    def get_queryset(self):
        return GameCollection.objects.filter(
            user=self.request.user
        ).prefetch_related('games')





class CollectionCreateView(LoginRequiredMixin, CreateView):
    model = GameCollection
    form_class = GameCollectionForm
    template_name = 'game_collections/collection_form.html'
    success_url = reverse_lazy('collection-list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)





class CollectionUpdateView(LoginRequiredMixin, UpdateView):
    model = GameCollection
    form_class = GameCollectionForm
    template_name = 'game_collections/collection_form.html'
    context_object_name = 'collection'

    def get_queryset(self):
        return GameCollection.objects.filter(
            user=self.request.user
        )

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_success_url(self):
        return reverse(
            'collection-detail',
            kwargs={'pk': self.object.pk}
        )




class CollectionDeleteView(LoginRequiredMixin, DeleteView):
    model = GameCollection
    template_name = 'game_collections/collection_confirm_delete.html'
    context_object_name = 'collection'
    success_url = reverse_lazy('collection-list')

    def get_queryset(self):
        return GameCollection.objects.filter(
            user=self.request.user
        )

