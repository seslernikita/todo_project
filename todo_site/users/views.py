from django.shortcuts import render, get_object_or_404
from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView, DetailView)
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .forms import ProfileEditForm



# Create your views here.
User = get_user_model()


class ProfileDetail(DetailView):
    """Страница пользователя"""

    model = User
    template_name = 'users/profile.html'
    context_object_name = 'user_profile'

    def get_object(self, queryset=None):
        # Получаем пользователя по username из URL
        username = self.kwargs.get('username')
        return get_object_or_404(User, username=username)


class ProfileEdit(LoginRequiredMixin, UpdateView):
    """Редактирование профиля пользователя"""

    model = User
    form_class = ProfileEditForm
    template_name = 'users/edit_profile.html'
    success_url = reverse_lazy('tasks:home')

    def get_object(self):
        return self.request.user

    def get_success_url(self):
        return reverse_lazy(
            'users:profile', kwargs={'username': self.request.user.username})
    
