from django.urls import path

from .views import (
    SignUpView,
    TaskCreateView,
    TaskDeleteView,
    TaskDetailView,
    TaskListView,
    TaskToggleCompleteView,
    TaskUpdateView,
)

urlpatterns = [
    path('', TaskListView.as_view(), name='task-list'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('tasks/new/', TaskCreateView.as_view(), name='task-create'),
    path('tasks/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('tasks/<int:pk>/edit/', TaskUpdateView.as_view(), name='task-update'),
    path('tasks/<int:pk>/delete/', TaskDeleteView.as_view(), name='task-delete'),
    path('tasks/<int:pk>/toggle/', TaskToggleCompleteView.as_view(), name='task-toggle'),
]
