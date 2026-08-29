from django.urls import path
from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.Home.as_view(), name='home'),
    path('tasks/create/', views.TaskCreate.as_view(), name='task_create'),
    path('task_list/', views.TaskListView.as_view(), name='task_list'),
    path(
        'task/<int:pk>/update/', views.TaskUpdate.as_view(), name='edit_task'
        ),
    path(
        'task/<int:pk>/complete/', views.complete_task_view, name='complete_task'
        ),
    path(
        'task/<int:pk>/delete/', views.TaskDelete.as_view(), name='delete_task'
    ),
]
