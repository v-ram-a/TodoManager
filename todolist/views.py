from django.shortcuts import render, redirect
from todolist.models import Task
from todolist.form import TaskForm
from django.contrib import messages
from todolist.form import DescriptionForm
from todolist.form import EditTaskForm
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

def homepage(request):
    return render(request, "todolist/main.html", {})

# @login_required
# def todolist(request):
#     if request.method == "POST":
#         form_data = TaskForm(request.POST or None)
#         if form_data.is_valid():
#             form_data.save()
#             messages.success(request, "Task added successfully!")
#             return redirect('todolist')   # prevents resubmission
#         else:
#             messages.error(request, "Failed to add task. Please check the form for errors.")
#             return redirect('todolist')   # prevents resubmission   
#     all_tasks = Task.objects.filter()
#     paginator = Paginator(all_tasks, 5)  # Show 5 tasks per page
#     page = request.GET.get('page')
    
#     all_tasks = paginator.get_page(page)
    
#     context = {
#         # 'page': 'Todo List',
#         'all_tasks': all_tasks,
#     }
#     return render(request, "todolist/index.html", context)


@login_required
def todolist(request):
    if request.method == "POST":
        form_data = TaskForm(request.POST)

        if form_data.is_valid():
            task = form_data.save(commit=False)
            task.user = request.user
            task.save()

            messages.success(request, "Task added successfully!")
            return redirect('todolist')

        else:
            messages.error(request, "Failed to add task. Please check the form for errors.")
            return redirect('todolist')

    all_tasks = Task.objects.filter(user=request.user)

    paginator = Paginator(all_tasks, 5)
    page = request.GET.get('page')
    all_tasks = paginator.get_page(page)

    context = {
        'all_tasks': all_tasks,
    }

    return render(request, "todolist/index.html", context)

@login_required
def delete_task(request, task_id):
    task = Task.objects.filter(id=task_id)
    task.delete()
    messages.success(request, "Task deleted successfully!")
    return redirect('todolist')   # prevents resubmission


@login_required
def edit_task(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if request.method == "POST":
        form_data = EditTaskForm(request.POST or None, instance = task_obj)
        if form_data.is_valid():
            form_data.save()
            messages.success(request, "Task updated successfully!")
            return redirect('todolist')   # prevents resubmission
        else:
            messages.error(request, "Failed to update task. Please check the form for errors.")
            return redirect('todolist')   # prevents resubmission
    context = {
        'task_obj': task_obj,
    }
    return render(request, "todolist/edit_task.html", context)


@login_required
def edit_desc(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if request.method == "POST":
        form_data = DescriptionForm(request.POST, instance = task_obj)
        if form_data.is_valid():
            form_data.save()
            messages.success(request, "Description updated successfully!")
            return redirect('todolist')   # prevents resubmission
        else:
            messages.error(request, "Failed to update description. Please check the form for errors.")
            return redirect('todolist')   # prevents resubmission
    context = {
        'task_obj': task_obj,
    }
    return render(request, "todolist/edit_desc.html", context)


@login_required
def complete(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if task_obj.is_completed:
        messages.info(request, "Task is already completed.")
        return redirect('todolist')   # prevents resubmission
    task_obj.is_completed = True
    task_obj.save()
    messages.success(request, "Task marked as completed!")
    return redirect('todolist')   #  prevents resubmission


@login_required
def pending(request, task_id):
    task_obj = Task.objects.get(id=task_id)
    if not task_obj.is_completed:
        messages.info(request, "Task is already pending.")
        return redirect('todolist')   # prevents resubmission
    task_obj.is_completed = False
    task_obj.save()
    messages.success(request, "Task marked as pending!")
    return redirect('todolist')   # prevents resubmission

def contact(request):
    context = {
        'page': 'Contact Page',
    }
    return render(request, "todolist/contact.html", context)

def about(request):
    context = {
        'page': 'About Page',
    }
    return render(request, "todolist/about.html", context)
