from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from . import views

app_name = 'users'

urlpatterns = [
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='users/login.html',
            success_url=reverse_lazy('tasks:task_list')
        ),
        name='login'
    ),
    path(
        'logout/',
        auth_views.LogoutView.as_view(
            template_name='users/logout.html'
            ),
        name='logout'
            ),
    path(
        'signup/',
        CreateView.as_view(
            form_class=UserCreationForm,
            success_url='/',
            template_name='users/signup.html'
            ),
        name='signup'
        ),
    path('edit_profile/', views.ProfileEdit.as_view(), name='edit_profile'),
    path('<str:username>/', views.ProfileDetail.as_view(), name='profile'),
]
