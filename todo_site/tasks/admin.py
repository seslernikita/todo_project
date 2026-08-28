from django.contrib import admin

from .models import Task
# Register your models here.


class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'is_done',
        'created_at',
        'due_date',
        'author'
    )
    list_editable = (
        'is_done',
    )
    list_filter = (
        'is_done',
        'due_date'
    )
    search_fields = (
        'title',
        'author'
    )


admin.site.register(Task, TaskAdmin)
