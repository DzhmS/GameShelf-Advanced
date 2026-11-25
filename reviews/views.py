
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .forms import ReviewForm
from .models import Review
from games.models import Game




class ReviewListView(ListView):
    model = Review
    template_name = 'reviews/review_list.html'
    context_object_name = 'reviews'

    def get_queryset(self):
        return Review.objects.select_related(
            'game', 'author'
        ).all()





class ReviewDetailView(DetailView):
    model = Review
    template_name = 'reviews/review_detail.html'
    context_object_name = 'review'

    def get_queryset(self):
        return Review.objects.select_related(
            'game', 'author'
        )





class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'
    success_url = reverse_lazy('review-list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_initial(self):
        initial = super().get_initial()
        game_id = self.request.GET.get('game')

        try:
            game_id = int(game_id)

            if game_id <= 0:
                game_id = None

        except (ValueError, TypeError):
            game_id = None


        if game_id and Game.objects.filter(pk=game_id).exists():
            initial['game'] = game_id
        return initial






class ReviewUpdateView(LoginRequiredMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'
    context_object_name = 'review'

    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user

        if user.is_superuser:
            return queryset

        if user.has_perm('reviews.change_review'):
            return queryset

        return queryset.filter(author=user)

    def get_success_url(self):
        return reverse(
            'review-detail',
            kwargs={'pk': self.object.pk}
        )




class ReviewDeleteView(LoginRequiredMixin, DeleteView):
    model = Review
    template_name = 'reviews/review_confirm_delete.html'
    context_object_name = 'review'

    success_url = reverse_lazy('review-list')


    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user

        if user.is_superuser:
            return queryset


        if user.has_perm('reviews.delete_review'):
            return queryset

        return queryset.filter(author=user)
