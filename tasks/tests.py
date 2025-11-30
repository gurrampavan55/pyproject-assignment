from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from .models import Task
from .scoring import calculate_task_score


class TaskModelTest(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            title="Test Task",
            description="Test Description",
            priority=5
        )

    def test_task_creation(self):
        self.assertEqual(self.task.title, "Test Task")
        self.assertFalse(self.task.completed)

    def test_task_str(self):
        self.assertEqual(str(self.task), "Test Task")


class ScoringAlgorithmTest(TestCase):
    def test_priority_scoring(self):
        task = Task.objects.create(
            title="High Priority",
            priority=10
        )
        score = calculate_task_score(task)
        self.assertGreater(score, 0)

    def test_due_date_urgency(self):
        future_date = timezone.now() + timedelta(days=1)
        task = Task.objects.create(
            title="Urgent Task",
            priority=5,
            due_date=future_date
        )
        score = calculate_task_score(task)
        self.assertGreater(score, 0)

    def test_completed_task_score(self):
        task = Task.objects.create(
            title="Completed Task",
            priority=10,
            completed=True
        )
        score = calculate_task_score(task)
        self.assertLess(score, 0)

