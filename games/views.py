
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
)
from django.db.models.functions import Lower
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)


from platforms.models import Platform
from .forms import GameForm, GenreForm
from .models import Game, Genre





class GameListView(ListView):
    model = Game
    template_name = 'games/game_list.html'
    context_object_name = 'games'

    def get_queryset(self):
        games = Game.objects.all().prefetch_related(
            'genres', 'platforms'
        )

        sort = self.request.GET.get('sort', 'title')
        genre_id = self.request.GET.get('genre')
        platform_id = self.request.GET.get('platform')

        try:
            genre_id = int(genre_id)

            if genre_id <= 0:
                genre_id = None

        except (ValueError, TypeError):
            genre_id = None


        try:
            platform_id = int(platform_id)

            if platform_id <= 0:
                platform_id = None

        except (ValueError, TypeError):
            platform_id = None

        allowed_sorts = (
            'title',
            '-title',
            'release_date',
            '-release_date',
        )

        if sort not in allowed_sorts:
            sort = 'title'

        if genre_id:
            games = games.filter(genres__pk=genre_id)

        if platform_id:
            games = games.filter(platforms__pk=platform_id)

        games = games.distinct()

        if sort == 'title':
            return games.order_by(Lower('title'))

        if sort == '-title':
            return games.order_by(Lower('title').desc())

        return games.order_by(sort)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        sort = self.request.GET.get('sort', 'title')
        allowed_sorts = (
            'title',
            '-title',
            'release_date',
            '-release_date',
        )

        if sort not in allowed_sorts:
            sort = 'title'

        context['genres'] = Genre.objects.all()
        context['platforms'] = Platform.objects.all()
        try:
            genre_id = int(self.request.GET.get('genre'))
            context['selected_genre'] = str(genre_id) if genre_id > 0 else None
        except (ValueError, TypeError):
            context['selected_genre'] = None

        try:
            platform_id = int(self.request.GET.get('platform'))
            context['selected_platform'] = str(platform_id) if platform_id > 0 else None
        except (ValueError, TypeError):
            context['selected_platform'] = None

        context['selected_sort'] = sort

        return context


class GameDetailView(DetailView):
    model = Game
    template_name = 'games/game_detail.html'
    context_object_name = 'game'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reviews'] = self.object.reviews.all()
        return context


class GameCreateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    CreateView
):
    model = Game
    form_class = GameForm
    template_name = 'games/game_form.html'
    permission_required = 'games.add_game'
    success_url = reverse_lazy('game-list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class GameUpdateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UpdateView
):
    model = Game
    form_class = GameForm
    template_name = 'games/game_form.html'
    context_object_name = 'game'
    permission_required = 'games.change_game'

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.is_superuser:
            return queryset

        return queryset.filter(
            created_by=self.request.user
        )

    def get_success_url(self):
        return reverse(
            'game-detail',
            kwargs={'pk': self.object.pk}
        )


class GameDeleteView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    DeleteView
):
    model = Game
    template_name = 'games/game_confirm_delete.html'
    context_object_name = 'game'
    permission_required = 'games.delete_game'
    success_url = reverse_lazy('game-list')

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.is_superuser:
            return queryset

        return queryset.filter(
            created_by=self.request.user
        )




class GenreListView(ListView):
    model = Genre
    template_name = 'genres/genre_list.html'
    context_object_name = 'genres'


class GenreDetailView(DetailView):
    model = Genre
    template_name = 'genres/genre_detail.html'
    context_object_name = 'genre'


class GenreCreateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    CreateView
):
    model = Genre
    form_class = GenreForm
    template_name = 'genres/genre_form.html'
    permission_required = 'games.add_genre'
    success_url = reverse_lazy('genre-list')


class GenreUpdateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UpdateView
):
    model = Genre
    form_class = GenreForm
    template_name = 'genres/genre_form.html'
    context_object_name = 'genre'
    permission_required = 'games.change_genre'

    def get_success_url(self):
        return reverse(
            'genre-detail',
            kwargs={'pk': self.object.pk}
        )


class GenreDeleteView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    DeleteView
):
    model = Genre
    template_name = 'genres/genre_confirm_delete.html'
    context_object_name = 'genre'
    permission_required = 'games.delete_genre'
    success_url = reverse_lazy('genre-list')
