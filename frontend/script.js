// API URL - automatically detects if running on same domain or uses environment variable
const API_BASE_URL = (() => {
    // If running on same domain (production), use relative URL
    if (window.location.hostname !== 'localhost' && window.location.hostname !== '127.0.0.1') {
        return '/api';
    }
    // For local development, use localhost
    return 'http://localhost:8000/api';
})();

// DOM Elements
const taskForm = document.getElementById('taskForm');
const tasksList = document.getElementById('tasksList');
const refreshBtn = document.getElementById('refreshBtn');

// Event Listeners
taskForm.addEventListener('submit', handleTaskSubmit);
refreshBtn.addEventListener('click', updateAllScores);

// Load tasks on page load
document.addEventListener('DOMContentLoaded', loadTasks);

// Functions
async function loadTasks() {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/`);
        const tasks = await response.json();
        displayTasks(tasks);
    } catch (error) {
        console.error('Error loading tasks:', error);
        showError('Failed to load tasks. Make sure the backend server is running.');
    }
}

function displayTasks(tasks) {
    if (tasks.length === 0) {
        tasksList.innerHTML = `
            <div class="empty-state">
                <h3>No tasks yet</h3>
                <p>Add a new task to get started!</p>
            </div>
        `;
        return;
    }

    tasksList.innerHTML = tasks.map(task => createTaskCard(task)).join('');
    
    // Add event listeners to action buttons
    tasks.forEach(task => {
        const card = document.getElementById(`task-${task.id}`);
        if (card) {
            const toggleBtn = card.querySelector('.toggle-complete');
            const deleteBtn = card.querySelector('.delete-task');
            
            if (toggleBtn) {
                toggleBtn.addEventListener('click', () => toggleTaskComplete(task.id));
            }
            if (deleteBtn) {
                deleteBtn.addEventListener('click', () => deleteTask(task.id));
            }
        }
    });
}

function createTaskCard(task) {
    const dueDate = task.due_date ? new Date(task.due_date).toLocaleString() : 'No due date';
    const score = task.score !== null ? task.score.toFixed(2) : 'N/A';
    const completedClass = task.completed ? 'completed' : '';
    const scoreColor = task.score > 50 ? '#28a745' : task.score > 0 ? '#ffc107' : '#dc3545';
    
    return `
        <div class="task-card ${completedClass}" id="task-${task.id}">
            <div class="task-header">
                <div class="task-title">${escapeHtml(task.title)}</div>
                <div class="task-score" style="background: ${scoreColor}">Score: ${score}</div>
            </div>
            ${task.description ? `<div class="task-description">${escapeHtml(task.description)}</div>` : ''}
            <div class="task-meta">
                <span>Priority: ${task.priority}/10</span>
                <span>Due: ${dueDate}</span>
                <span>Created: ${new Date(task.created_at).toLocaleDateString()}</span>
            </div>
            <div class="task-actions">
                <button class="btn-secondary toggle-complete">
                    ${task.completed ? 'Mark Incomplete' : 'Mark Complete'}
                </button>
                <button class="btn-danger delete-task">Delete</button>
            </div>
        </div>
    `;
}

async function handleTaskSubmit(e) {
    e.preventDefault();
    
    const formData = new FormData(taskForm);
    const taskData = {
        title: formData.get('title'),
        description: formData.get('description'),
        priority: parseInt(formData.get('priority')),
        due_date: formData.get('dueDate') || null,
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(taskData),
        });
        
        if (response.ok) {
            taskForm.reset();
            loadTasks();
        } else {
            const error = await response.json();
            showError('Failed to create task: ' + JSON.stringify(error));
        }
    } catch (error) {
        console.error('Error creating task:', error);
        showError('Failed to create task. Make sure the backend server is running.');
    }
}

async function toggleTaskComplete(taskId) {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/${taskId}/`);
        const task = await response.json();
        
        const updatedTask = {
            ...task,
            completed: !task.completed
        };
        
        const updateResponse = await fetch(`${API_BASE_URL}/tasks/${taskId}/`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(updatedTask),
        });
        
        if (updateResponse.ok) {
            loadTasks();
        } else {
            showError('Failed to update task');
        }
    } catch (error) {
        console.error('Error updating task:', error);
        showError('Failed to update task');
    }
}

async function deleteTask(taskId) {
    if (!confirm('Are you sure you want to delete this task?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/${taskId}/`, {
            method: 'DELETE',
        });
        
        if (response.ok) {
            loadTasks();
        } else {
            showError('Failed to delete task');
        }
    } catch (error) {
        console.error('Error deleting task:', error);
        showError('Failed to delete task');
    }
}

async function updateAllScores() {
    try {
        refreshBtn.disabled = true;
        refreshBtn.textContent = 'Updating...';
        
        const response = await fetch(`${API_BASE_URL}/tasks/update-scores/`, {
            method: 'POST',
        });
        
        if (response.ok) {
            const tasks = await response.json();
            displayTasks(tasks);
        } else {
            showError('Failed to update scores');
        }
    } catch (error) {
        console.error('Error updating scores:', error);
        showError('Failed to update scores');
    } finally {
        refreshBtn.disabled = false;
        refreshBtn.textContent = 'Refresh Scores';
    }
}

function showError(message) {
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error';
    errorDiv.textContent = message;
    tasksList.insertBefore(errorDiv, tasksList.firstChild);
    
    setTimeout(() => {
        errorDiv.remove();
    }, 5000);
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

