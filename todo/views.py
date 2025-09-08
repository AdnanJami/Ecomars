from django.shortcuts import render, redirect
from .models import task
# Create your views here.
def addtask(request):
    task_title = request.POST.get('task')
    task.objects.create(title=task_title)
    return redirect('todo_list')

def mark_complete(request, task_id):
    task_item = task.objects.get(id=task_id)
    task_item.is_complete = True
    task_item.save()
    return redirect('todo_list')
def delete_task(request, task_id):
    task_item = task.objects.get(id=task_id)
    task_item.delete()
    return redirect('todo_list')
def mark_undone(request, task_id):
    task_item = task.objects.get(id=task_id)
    task_item.is_complete = False
    task_item.save()
    return redirect('todo_list')
def edit_task(request, task_id):
    task_item = task.objects.get(id=task_id)
    if request.method == 'POST':
        new_title = request.POST.get('task')
        task_item.title = new_title
        task_item.save()
        return redirect('todo_list')
    else:
        context={'task': task_item}
        return render(request, 'editask.html',context)