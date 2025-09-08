from django.urls import path
from . import views

urlpatterns = [
    # Define your todo app URL patterns here
    path('addtask/', views.addtask, name='addtask'),
    path('mark_complete/<int:task_id>/', views.mark_complete, name='mark_complete'),
    path('delete_task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('mark_undone/<int:task_id>/', views.mark_undone, name='mark_undone'),
    path('edit_task/<int:task_id>/', views.edit_task, name='edit_task'),
]
