from django.shortcuts import render
from todo.models import task
def todo_list(request):
    not_task = task.objects.filter(is_complete=False).order_by('-date_created')
    completed_task = task.objects.filter(is_complete=True).order_by('-updated_at')
    todo={
        'task': not_task,
        'completed_task': completed_task
    }
     
    # Logic to retrieve and display todo items
    return render(request, 'home-todo.html', todo)