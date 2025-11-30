# Deployment Guide - Task Analyzer

This guide covers multiple options for deploying your Task Analyzer application to production.

## Table of Contents
1. [Render (Recommended - Free Tier)](#render)
2. [Railway](#railway)
3. [PythonAnywhere](#pythonanywhere)
4. [Vercel/Netlify (Frontend) + Render/Railway (Backend)](#vercelnetlify)
5. [Manual VPS Deployment](#manual-vps)

---

## Option 1: Render (Recommended) {#render}

**Render** offers a free tier and is easy to use. It can host both frontend and backend together.

### Steps:

1. **Create a Render Account**
   - Go to [render.com](https://render.com)
   - Sign up with GitHub

2. **Prepare Your Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

3. **Deploy on Render**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: task-analyzer
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt && python manage.py migrate`
     - **Start Command**: `gunicorn backend.wsgi`
     - **Plan**: Free

4. **Set Environment Variables** (in Render Dashboard):
   ```
   SECRET_KEY=your-generated-secret-key-here
   DEBUG=False
   ALLOWED_HOSTS=your-app-name.onrender.com
   FRONTEND_URL=https://your-app-name.onrender.com
   ```

5. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment (5-10 minutes)
   - Your app will be live at: `https://your-app-name.onrender.com`

### Using render.yaml (Alternative):
If you created `render.yaml`, you can use it:
- Go to Dashboard → New → Blueprint
- Connect your repo
- Render will auto-detect and use `render.yaml`

---

## Option 2: Railway {#railway}

**Railway** is another excellent free-tier option.

### Steps:

1. **Create Railway Account**
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub

2. **Deploy**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Configure**
   - Railway auto-detects Python
   - Add environment variables:
     ```
     SECRET_KEY=your-secret-key
     DEBUG=False
     ALLOWED_HOSTS=*.railway.app
     ```

4. **Set Start Command**
   - In Settings → Deploy:
     - Start Command: `gunicorn backend.wsgi --bind 0.0.0.0:$PORT`

5. **Get Your URL**
   - Railway provides a URL like: `https://your-app.railway.app`

---

## Option 3: PythonAnywhere {#pythonanywhere}

**PythonAnywhere** offers a free tier for Python web apps.

### Steps:

1. **Create Account**
   - Go to [pythonanywhere.com](https://www.pythonanywhere.com)
   - Sign up for free account

2. **Upload Files**
   - Use Files tab to upload your project
   - Or use Git: `git clone <your-repo-url>`

3. **Set Up Virtual Environment**
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 task-analyzer
   pip install -r requirements.txt
   ```

4. **Configure Web App**
   - Go to Web tab
   - Click "Add a new web app"
   - Choose "Manual configuration" → Python 3.10
   - Set source code path: `/home/yourusername/task-analyzer`

5. **Edit WSGI File**
   - Click on WSGI configuration file
   - Replace content with:
   ```python
   import sys
   import os
   
   path = '/home/yourusername/task-analyzer'
   if path not in sys.path:
       sys.path.append(path)
   
   os.environ['DJANGO_SETTINGS_MODULE'] = 'backend.settings'
   
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

6. **Set Environment Variables**
   - In Web tab → Static files:
     - URL: `/static/`
     - Directory: `/home/yourusername/task-analyzer/staticfiles`
   - In Web tab → Environment variables:
     ```
     SECRET_KEY=your-secret-key
     DEBUG=False
     ```

7. **Run Migrations**
   ```bash
   python manage.py migrate
   python manage.py collectstatic
   ```

8. **Reload Web App**
   - Click green "Reload" button

---

## Option 4: Separate Frontend & Backend {#vercelnetlify}

Deploy frontend to **Vercel/Netlify** and backend to **Render/Railway**.

### Frontend (Vercel/Netlify):

1. **Update script.js** to use your backend URL:
   ```javascript
   const API_BASE_URL = 'https://your-backend-url.onrender.com/api';
   ```

2. **Deploy to Vercel:**
   - Go to [vercel.com](https://vercel.com)
   - Import your repo
   - Set root directory: `frontend`
   - Deploy

3. **Deploy to Netlify:**
   - Go to [netlify.com](https://netlify.com)
   - Drag & drop `frontend` folder
   - Or connect GitHub repo

### Backend (Render/Railway):
- Follow steps from Option 1 or 2
- Update CORS settings with frontend URL

---

## Option 5: Manual VPS Deployment {#manual-vps}

For VPS (DigitalOcean, AWS EC2, etc.):

### Steps:

1. **SSH into your server**
   ```bash
   ssh user@your-server-ip
   ```

2. **Install dependencies**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv nginx
   ```

3. **Clone repository**
   ```bash
   git clone <your-repo-url>
   cd task-analyzer
   ```

4. **Set up virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Configure environment**
   ```bash
   export SECRET_KEY='your-secret-key'
   export DEBUG=False
   export ALLOWED_HOSTS='your-domain.com'
   ```

6. **Run migrations**
   ```bash
   python manage.py migrate
   python manage.py collectstatic
   ```

7. **Set up Gunicorn**
   ```bash
   pip install gunicorn
   gunicorn backend.wsgi --bind 0.0.0.0:8000
   ```

8. **Configure Nginx**
   Create `/etc/nginx/sites-available/task-analyzer`:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
       
       location /static/ {
           alias /path/to/task-analyzer/staticfiles/;
       }
   }
   ```
   
   Enable site:
   ```bash
   sudo ln -s /etc/nginx/sites-available/task-analyzer /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

9. **Set up systemd service** (optional, for auto-start):
   Create `/etc/systemd/system/task-analyzer.service`:
   ```ini
   [Unit]
   Description=Task Analyzer Gunicorn
   After=network.target
   
   [Service]
   User=your-user
   WorkingDirectory=/path/to/task-analyzer
   Environment="PATH=/path/to/task-analyzer/venv/bin"
   ExecStart=/path/to/task-analyzer/venv/bin/gunicorn backend.wsgi --bind 127.0.0.1:8000
   
   [Install]
   WantedBy=multi-user.target
   ```
   
   Enable service:
   ```bash
   sudo systemctl enable task-analyzer
   sudo systemctl start task-analyzer
   ```

10. **Set up SSL (Let's Encrypt)**
    ```bash
    sudo apt install certbot python3-certbot-nginx
    sudo certbot --nginx -d your-domain.com
    ```

---

## Post-Deployment Checklist

- [ ] Set `DEBUG=False` in production
- [ ] Generate a secure `SECRET_KEY`
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Configure CORS with your frontend URL
- [ ] Run `python manage.py collectstatic`
- [ ] Set up database backups (if using PostgreSQL)
- [ ] Configure environment variables securely
- [ ] Test all API endpoints
- [ ] Set up monitoring/logging (optional)

---

## Generating a Secure Secret Key

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Or use:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

## Troubleshooting

### Static files not loading?
- Run: `python manage.py collectstatic`
- Check `STATIC_ROOT` and `STATIC_URL` in settings
- Verify static files path in web server config

### CORS errors?
- Update `CORS_ALLOWED_ORIGINS` with your frontend URL
- Or set `FRONTEND_URL` environment variable

### Database errors?
- Make sure migrations are run: `python manage.py migrate`
- Check database connection settings

### 500 errors?
- Check server logs
- Verify `SECRET_KEY` is set
- Check `ALLOWED_HOSTS` includes your domain

---

## Quick Deploy Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Create superuser (optional)
python manage.py createsuperuser

# Run with Gunicorn
gunicorn backend.wsgi --bind 0.0.0.0:8000
```

---

## Recommended: Render (Easiest)

For the easiest deployment experience, I recommend **Render**:
- ✅ Free tier available
- ✅ Automatic HTTPS
- ✅ Easy GitHub integration
- ✅ Automatic deployments
- ✅ Built-in PostgreSQL (optional)

Just push to GitHub and connect to Render!

