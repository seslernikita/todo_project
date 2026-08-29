from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.views import generic
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from .forms import TaskForm
from .models import Task


# Create your views here.
User = get_user_model()


class Home(generic.TemplateView):
    """Домашняя страница."""
    template_name = 'tasks/home.html'


class TaskBase(LoginRequiredMixin):
    """Базовый класс для остальных CBV."""
    model = Task

    def get_queryset(self):
        """Пользователь может работать только со своими задачами."""
        return self.model.objects.filter(author=self.request.user)


class TaskListView(TaskBase, generic.ListView):
    """Страница со списками всех задач"""
    model = Task
    template_name = 'tasks/task_list.html'
    paginate_by = 10

    def get_queryset(self):
        """Возвращает задачи только текущего пользователя."""
        return super().get_queryset()


class TaskCreate(TaskBase, generic.CreateView):
    """Добавление задача."""
    form_class = TaskForm
    template_name = 'tasks/form.html'
    success_url = reverse_lazy('tasks:task_list')

    def form_valid(self, form):
        task = form.save(commit=False)
        task.author = self.request.user
        print(f"Автор в задаче: {task.author}") 
        task.save()
        return super().form_valid(form)

    def form_invalid(self, form):
        # Если форма невалидна, просто перезагрузи страницу с ошибками
        return self.render_to_response(self.get_context_data(form=form))


class TaskUpdate(TaskBase, generic.UpdateView):
    """Редактирование задач."""
    model = Task
    form_class = TaskForm
    template_name = 'tasks/form.html'
    success_url = reverse_lazy('tasks:task_list')

    def get_queryset(self):
        return super().get_queryset()


class TaskDelete(TaskBase, generic.DeleteView):
    """Удаление задач."""
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('tasks:task_list')

def complete_task_view(request, pk):
    """Пометить задачу выполненной"""
    Task.objects.filter(id=pk).update(is_done=True)
    return HttpResponseRedirect(reverse_lazy('tasks:task_list'))
