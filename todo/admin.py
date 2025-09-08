from django.contrib import admin
from .models import task
# Register your models here.
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_complete', 'date_created', 'updated_at')
    list_filter = ('is_complete', 'date_created', 'updated_at')
    search_fields = ('title',)

admin.site.register(task, TaskAdmin)
