from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import SignUpForm, TaskForm
from .models import Task


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('task-list')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class TaskQuerysetMixin(LoginRequiredMixin):
    model = Task

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


class TaskListView(TaskQuerysetMixin, ListView):
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.GET.get('status')
        query = self.request.GET.get('q', '').strip()
        if status == 'active':
            queryset = queryset.filter(completed=False)
        elif status == 'done':
            queryset = queryset.filter(completed=True)
        elif status == 'overdue':
            queryset = queryset.filter(completed=False, due_date__lt=timezone.localdate())
        if query:
            queryset = queryset.filter(Q(title__icontains=query) | Q(description__icontains=query))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        all_tasks = Task.objects.filter(user=self.request.user)
        context['status'] = self.request.GET.get('status', 'all')
        context['query'] = self.request.GET.get('q', '').strip()
        context['stats'] = {
            'total': all_tasks.count(),
            'active': all_tasks.filter(completed=False).count(),
            'done': all_tasks.filter(completed=True).count(),
            'overdue': all_tasks.filter(completed=False, due_date__lt=timezone.localdate()).count(),
        }
        return context


class TaskDetailView(TaskQuerysetMixin, DetailView):
    template_name = 'tasks/task_detail.html'


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, 'Task created.')
        return super().form_valid(form)


class TaskUpdateView(TaskQuerysetMixin, UpdateView):
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task-list')

    def form_valid(self, form):
        messages.success(self.request, 'Task updated.')
        return super().form_valid(form)


class TaskDeleteView(TaskQuerysetMixin, DeleteView):
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task-list')

    def form_valid(self, form):
        messages.success(self.request, 'Task deleted.')
        return super().form_valid(form)


class TaskToggleCompleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk, user=request.user)
        task.completed = not task.completed
        task.save(update_fields=['completed', 'updated_at'])
        messages.success(request, 'Task status updated.')
        return redirect('task-list')
