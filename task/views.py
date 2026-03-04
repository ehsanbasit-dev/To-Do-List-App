from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Task

class TaskListView(ListView):
    model =  Task
    template_name = "task/task_list.html"
    context_object_name = "tasks"

class TaskCreateView(CreateView):
    model = Task
    fields = ["title","descriptions"]
    template_name = "task/create_form.html"
    success_url = "/task/list/"

class TaskUpdateView(UpdateView):
    model = Task
    fields = ["title","descriptions","is_completed"]
    template_name = "task/create_form.html"
    success_url = "/task/list/"

class TaskDeleteView(DeleteView):
    model = Task
    template_name = "task/confirmation_delete.html"
    success_url = "/task/list/"
    


