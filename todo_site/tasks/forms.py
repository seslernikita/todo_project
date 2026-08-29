from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """Форма для создания или обновления задачи."""

    class Meta:
        model = Task
        fields = ('title', 'description', 'due_date', 'is_done')
        widgets = {
            'due_date': forms.DateTimeInput(attrs={'type': 'date'},
                                            format='%Y-%m-%d')
        }