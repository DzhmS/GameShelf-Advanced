from django.contrib.auth import get_user_model
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import AppUserCreationForm

from django.views.generic import DetailView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import AppUserProfileForm

from django.db import transaction
from accounts.tasks import send_welcome_email_task

class RegisterView(CreateView):

    model = get_user_model()
    form_class = AppUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')


    def form_valid(self, form):
        response = super().form_valid(form)
        email = self.object.email

        transaction.on_commit(
            lambda: send_welcome_email_task.delay(email)
        )

        return response



class ProfileDetailView(LoginRequiredMixin, DetailView):
    model = get_user_model()
    template_name = 'accounts/profile_detail.html'
    context_object_name = 'profile_user'

    def get_object(self, queryset=None):
        return self.request.user


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = get_user_model()
    form_class = AppUserProfileForm
    template_name = 'accounts/profile_form.html'
    success_url = reverse_lazy('profile-detail')

    def get_object(self, queryset=None):
        return self.request.user


