
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
)
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .forms import PlatformForm
from .models import Platform




class PlatformListView(ListView):
    model = Platform
    template_name = 'platforms/platform_list.html'
    context_object_name = 'platforms'




class PlatformDetailView(DetailView):
    model = Platform
    template_name = 'platforms/platform_detail.html'
    context_object_name = 'platform'




class PlatformCreateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    CreateView
):
    model = Platform
    form_class = PlatformForm
    template_name = 'platforms/platform_form.html'
    permission_required = 'platforms.add_platform'
    success_url = reverse_lazy('platform-list')




class PlatformUpdateView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UpdateView
):
    model = Platform
    form_class = PlatformForm
    template_name = 'platforms/platform_form.html'
    context_object_name = 'platform'
    permission_required = 'platforms.change_platform'

    def get_success_url(self):
        return reverse(
            'platform-detail',
            kwargs={'pk': self.object.pk}
        )




class PlatformDeleteView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    DeleteView
):
    model = Platform
    template_name = 'platforms/platform_confirm_delete.html'
    context_object_name = 'platform'
    permission_required = 'platforms.delete_platform'
    success_url = reverse_lazy('platform-list')
