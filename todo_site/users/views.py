from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView, DetailView)
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .forms import UserEditForm, ProfileEditForm
from .models import Profile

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
    form_class = UserEditForm
    template_name = 'users/edit_profile.html'

    def get_object(self):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        profile = Profile.objects.filter(user=user).first() or Profile.objects.create(user=user)
        context['profile_form'] = ProfileEditForm(instance=profile)
        return context

    def get_success_url(self):
        return reverse_lazy(
            'users:profile', kwargs={'username': self.request.user.username})
    def form_valid(self, form):
        # Сохраняем профиль
        user = form.save(commit=False)
        profile_form = ProfileEditForm(self.request.POST, self.request.FILES, instance=user.profile)
        print(user, user.profile, form.is_valid(), profile_form.is_valid())
        if profile_form.is_valid():
            user.save()
            profile_form.save()
            return redirect(self.get_success_url())
        else:
            print(0/0)
            return self.form_invalid(profile_form)

    def get_success_url(self):
        return reverse_lazy('users:profile', kwargs={'username': self.get_object().username})
