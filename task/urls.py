from django.contrib import admin
from django.urls import path
from .views import TaskListView,TaskCreateView,TaskUpdateView,TaskDeleteView

urlpatterns = [
    path('list/', TaskListView.as_view() ,name="task-list" ),
    path('add/', TaskCreateView.as_view() ,name="task-add" ),
    path('update/<int:pk>/', TaskUpdateView.as_view() ,name="task-update" ),
    path('delete/<int:pk>/', TaskDeleteView.as_view() ,name="task-delete" ),
]