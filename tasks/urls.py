from django.urls import path
from . import views

urlpatterns = [
    path('tasks/', views.task_list, name='task-list'),
    path('tasks/<int:pk>/', views.task_detail, name='task-detail'),
    path('tasks/<int:pk>/score/', views.update_task_score, name='task-score'),
    path('tasks/update-scores/', views.update_all_scores, name='update-all-scores'),
]

