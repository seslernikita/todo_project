from django import forms
from django.contrib.auth import get_user_model
from django.forms import inlineformset_factory

from users.models import Profile

User = get_user_model()


class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email',)


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('profile_pic',)
