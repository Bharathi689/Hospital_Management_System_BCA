Step 0: Prerequisites

Make sure your project is ready to deploy:

requirements.txt exists

settings.py is configured for production (e.g., DEBUG = False)

ALLOWED_HOSTS includes Render domain

Install Git if you haven’t, because Render uses Git repositories.

Step 1: Prepare Django for Deployment
1.1 Create requirements.txt

From your virtual environment:

pip freeze > requirements.txt

This ensures Render knows what packages to install (Django, etc.).

1.2 Update settings.py

Set DEBUG to False:

DEBUG = False

Add Render domain to ALLOWED_HOSTS:

ALLOWED_HOSTS = ['your-app-name.onrender.com']

Static files (Render serves static files via WhiteNoise):

# At the top of settings.py
import os

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# WhiteNoise (add in MIDDLEWARE)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # add this
    # ... other middleware
]
Step 2: Add Procfile

Create a file named Procfile in the project root (next to manage.py) with:

web: gunicorn hospital_management.wsgi

Render uses Gunicorn to run Django in production.

Step 3: Initialize Git

If not already a Git repo:

git init
git add .
git commit -m "Initial commit for deployment"
Step 4: Push to GitHub (optional)

Render can pull directly from GitHub:

git remote add origin https://github.com/yourusername/Hospital_Management_System_BCA.git
git branch -M main
git push -u origin main
Step 5: Create a Render Account

Go to https://render.com

Sign up and connect your GitHub account

Click New → Web Service

Step 6: Configure Render Web Service

Name: hospital-management-system

Region: choose your closest region

Branch: main (or whatever your branch is)

Root Directory: / (if manage.py is in root)

Build Command:

pip install -r requirements.txt

Start Command:

gunicorn hospital_management.wsgi

Environment Variables: (click "Add Environment Variable")

Key	Value
SECRET_KEY	your Django secret key
DEBUG	False
DATABASE_URL	leave empty if using SQLite, or use Postgres URL if you add DB
Step 7: Deploy

Click Create Web Service

Render will build and deploy your app automatically

You will get a URL like:

https://hospital-management-system.onrender.com
Step 8: Collect Static Files

If you use static files (CSS, JS, images):

python manage.py collectstatic

Render can also run this automatically in Build Command:

pip install -r requirements.txt && python manage.py collectstatic --noinput
Step 9: Test Your Deployment

Visit your Render URL

Admin panel: /admin

Login with your superuser credentials

Optional: Use PostgreSQL on Render

Create a PostgreSQL Database on Render

Update settings.py:

import dj_database_url

DATABASES = {
    'default': dj_database_url.config(default=os.environ.get('DATABASE_URL'))
}

Install dependency:

pip install psycopg2-binary dj-database-url

This is recommended for production instead of SQLite.
