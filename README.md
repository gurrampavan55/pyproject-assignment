# Task Analyzer

A Django-based task management application with custom scoring algorithm for task prioritization.

## 🚀 Quick Deploy to Production

**Easiest Option: Render (Free Tier)**
1. Push code to GitHub
2. Go to [render.com](https://render.com) and sign up
3. Create new Web Service → Connect GitHub repo
4. Set build command: `pip install -r requirements.txt && python manage.py migrate`
5. Set start command: `gunicorn backend.wsgi`
6. Add environment variables (see DEPLOYMENT.md)
7. Deploy!

**For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)**

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Database Migrations
```bash
python manage.py makemigrations
```

### 3. Apply Migrations
```bash
python manage.py migrate
```

### 4. (Optional) Create Admin User
```bash
python manage.py createsuperuser
```

## Running the Application

### Start the Django Backend Server
```bash
python manage.py runserver
```

The API will be available at: `http://localhost:8000/api/`

### Access the Frontend

1. Open `frontend/index.html` in your web browser
2. Or serve it using a simple HTTP server:
   ```bash
   # Using Python
   cd frontend
   python -m http.server 8080
   ```
   Then open: `http://localhost:8080`

## API Endpoints

- `GET /api/tasks/` - List all tasks
- `POST /api/tasks/` - Create a new task
- `GET /api/tasks/<id>/` - Get task details
- `PUT /api/tasks/<id>/` - Update a task
- `DELETE /api/tasks/<id>/` - Delete a task
- `POST /api/tasks/<id>/score/` - Update task score
- `POST /api/tasks/update-scores/` - Update all task scores

## Customizing the Scoring Algorithm

Edit `tasks/scoring.py` to modify the `calculate_task_score()` function with your custom algorithm.

## Project Structure

```
task-analyzer/
├── backend/          # Django project settings
├── tasks/            # Main app with models, views, and scoring
├── frontend/         # HTML, CSS, and JavaScript
├── manage.py         # Django management script
└── requirements.txt  # Python dependencies
```

