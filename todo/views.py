from django.shortcuts import get_object_or_404, redirect, render

from .models import Todo

def todo_list(request):

    if request.method == "GET":
        todos = Todo.objects.all()
        context = {"todos": todos, "task_count": todos.count()}   
        return render(request, "todo/list.html", context=context)

    # POST methods
    if "add_task" in request.POST:
        title = request.POST.get("title")
        if title:
            Todo.objects.create(title=title)
    
    elif "edit_task" in request.POST:
        task_id = request.POST.get("task_id")
        new_title = request.POST.get("new_title")
        todo = get_object_or_404(Todo, id=task_id)
        todo.title = new_title
        todo.save()
    
    elif "delete_task" in request.POST:
        task_id = request.POST.get("task_id")
        todo = get_object_or_404(Todo, id=task_id)
        todo.delete()
    
    elif "clear_all" in request.POST:
        Todo.objects.all().delete()

    return redirect("todo_list")
