# 🚀 Quick Deploy Guide

## Fastest Way: Render (5 minutes)

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Ready for deployment"
git remote add origin https://github.com/yourusername/task-analyzer.git
git push -u origin main
```

### Step 2: Deploy on Render
1. Go to [render.com](https://render.com) → Sign up with GitHub
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository
4. Fill in:
   - **Name**: `task-analyzer` (or any name)
   - **Environment**: `Python 3`
   - **Build Command**: 
     ```
     pip install -r requirements.txt && python manage.py migrate
     ```
   - **Start Command**: 
     ```
     gunicorn backend.wsgi
     ```
   - **Plan**: Free

### Step 3: Set Environment Variables
Click "Environment" tab and add:
```
SECRET_KEY=<generate using: python generate_secret_key.py>
DEBUG=False
ALLOWED_HOSTS=your-app-name.onrender.com
FRONTEND_URL=https://your-app-name.onrender.com
```

### Step 4: Deploy!
Click **"Create Web Service"** and wait 5-10 minutes.

Your app will be live at: `https://your-app-name.onrender.com` 🎉

---

## Alternative: Railway (Similar to Render)

1. Go to [railway.app](https://railway.app) → Sign up
2. **New Project** → **Deploy from GitHub**
3. Select your repo
4. Add environment variables (same as above)
5. Railway auto-detects Python and deploys!

---

## Generate Secret Key

Run this command:
```bash
python generate_secret_key.py
```

Or use Django directly:
```bash
python manage.py shell -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

## That's It!

Once deployed, your app will:
- ✅ Serve both frontend and backend from one URL
- ✅ Have automatic HTTPS
- ✅ Auto-deploy on every git push
- ✅ Be accessible worldwide

**Need more details?** See [DEPLOYMENT.md](DEPLOYMENT.md) for advanced options.

