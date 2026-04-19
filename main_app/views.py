from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.contrib.auth.models import User
from django.http import HttpResponse
# Create your views here.

def create_user(request):
    user = User.objects.create_user(
        username="test",
        password=1
    )
    
    return HttpResponse(f'User {user.username} created')

def create_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        Task.objects.create(
            title=title,
            description=description,
            creator=request.user
        )

        return redirect("task_list")

    return render(request, "main_app/create_task.html")

def change_task_status(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    task.status = Task.Status.DONE
    task.save()

    return redirect("task_list")

def appoint_task_to_new_user(request, user_id):
    user = User.objects.get(id=user_id)

    task = Task.objects.create(
        title = "New title",
        description = "New description",
        creator= user
    )
    
    return HttpResponse(f"Task appointed to {user.username}")

def task_list(request):
    tasks = Task.objects.all()
    return render(request, "main_app/task_list.html", {"tasks": tasks})