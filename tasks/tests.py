from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from django.urls import reverse

from .models import Task


User = get_user_model()


class TaskViewsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='maria', password='pass12345')
        self.other_user = User.objects.create_user(username='other', password='pass12345')
        self.task = Task.objects.create(user=self.user, title='Buy milk')
        self.other_task = Task.objects.create(user=self.other_user, title='Hidden task')

    def test_login_required_for_task_list(self):
        response = self.client.get(reverse('task-list'))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response['Location'])

    def test_user_sees_only_own_tasks(self):
        self.client.login(username='maria', password='pass12345')

        response = self.client.get(reverse('task-list'))

        self.assertContains(response, 'Buy milk')
        self.assertNotContains(response, 'Hidden task')

    def test_user_cannot_open_someone_elses_task(self):
        self.client.login(username='maria', password='pass12345')

        response = self.client.get(reverse('task-detail', args=[self.other_task.pk]))

        self.assertEqual(response.status_code, 404)

    def test_create_task_sets_current_user(self):
        self.client.login(username='maria', password='pass12345')

        response = self.client.post(
            reverse('task-create'),
            {
                'title': 'Write tests',
                'description': '',
                'priority': Task.Priority.HIGH,
                'completed': '',
                'due_date': '',
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(user=self.user, title='Write tests').exists())

    def test_search_filters_tasks_by_title(self):
        Task.objects.create(user=self.user, title='Plan weekend')
        self.client.login(username='maria', password='pass12345')

        response = self.client.get(reverse('task-list'), {'q': 'weekend'})

        self.assertContains(response, 'Plan weekend')
        self.assertNotContains(response, 'Buy milk')

    def test_overdue_filter_shows_only_overdue_tasks(self):
        overdue = Task.objects.create(
            user=self.user,
            title='Past task',
            due_date=timezone.localdate() - timedelta(days=1),
        )
        Task.objects.create(
            user=self.user,
            title='Future task',
            due_date=timezone.localdate() + timedelta(days=1),
        )
        self.client.login(username='maria', password='pass12345')

        response = self.client.get(reverse('task-list'), {'status': 'overdue'})

        self.assertContains(response, overdue.title)
        self.assertNotContains(response, 'Future task')

    def test_toggle_task_completion(self):
        self.client.login(username='maria', password='pass12345')

        response = self.client.post(reverse('task-toggle', args=[self.task.pk]))

        self.task.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertTrue(self.task.completed)
