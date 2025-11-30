"""
Custom scoring algorithm for task prioritization.
This is where you implement your task scoring logic.
"""

from datetime import datetime, timezone
from .models import Task


def calculate_task_score(task):
    """
    Calculate a priority score for a task.
    Higher scores indicate higher priority.
    
    Args:
        task: Task instance
        
    Returns:
        float: Priority score
    """
    score = 0.0
    
    # Base priority weight
    score += task.priority * 10
    
    # Urgency based on due date
    if task.due_date:
        now = datetime.now(timezone.utc)
        time_until_due = (task.due_date - now).total_seconds()
        
        # More urgent tasks get higher scores
        if time_until_due > 0:
            # Normalize: tasks due soon get higher scores
            days_until_due = time_until_due / (24 * 3600)
            urgency_score = max(0, 100 - (days_until_due * 5))
            score += urgency_score
        else:
            # Overdue tasks get very high scores
            score += 200
    
    # Age factor: older tasks get slight boost
    age_days = (datetime.now(timezone.utc) - task.created_at).days
    score += min(age_days * 0.5, 20)
    
    # Completion status: completed tasks get negative score
    if task.completed:
        score = -100
    
    return round(score, 2)


def update_all_task_scores():
    """
    Update scores for all tasks in the database.
    """
    tasks = Task.objects.all()
    for task in tasks:
        task.score = calculate_task_score(task)
        task.save()

