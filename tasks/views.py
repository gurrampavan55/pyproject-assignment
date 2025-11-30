from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Task
from .scoring import calculate_task_score, update_all_task_scores
from .serializers import TaskSerializer


@api_view(['GET', 'POST'])
def task_list(request):
    """
    List all tasks or create a new task.
    """
    if request.method == 'GET':
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            task = serializer.save()
            # Calculate and save score when task is created
            task.score = calculate_task_score(task)
            task.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def task_detail(request, pk):
    """
    Retrieve, update or delete a task.
    """
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'GET':
        serializer = TaskSerializer(task)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            updated_task = serializer.save()
            # Recalculate score after update
            updated_task.score = calculate_task_score(updated_task)
            updated_task.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
def update_task_score(request, pk):
    """
    Manually update the score for a specific task.
    """
    task = get_object_or_404(Task, pk=pk)
    task.score = calculate_task_score(task)
    task.save()
    serializer = TaskSerializer(task)
    return Response(serializer.data)


@api_view(['POST'])
def update_all_scores(request):
    """
    Update scores for all tasks.
    """
    update_all_task_scores()
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

