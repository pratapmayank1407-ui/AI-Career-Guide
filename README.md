<<<<<<< HEAD
# AI Career Guide — Professional MCA Final-Year Project

A polished Django web application for technology career discovery. It combines a rule-based career recommendation engine with interactive assessments, career profiles, learning roadmaps and a lightweight career assistant.

## Technology Stack
- Python 3.11+
- Django 5.2
- SQLite (development)
- HTML5, CSS3, JavaScript
- Bootstrap 5.3
- WhiteNoise for static files
- Gunicorn for production

## Features
- Modern responsive landing page
- Animated hero section and scroll-reveal effects
- Career cards for Python, Web Development, Data Science, AI/ML and Cyber Security
- Personalized five-question career assessment
- Match score and recommended career
- Skill progression visualization
- Stage-by-stage learning roadmap
- Career guidance chat with rule-based responses
- Django Admin-ready Assessment model
- Production-oriented static file configuration

## Run locally
Open PowerShell in the folder containing `manage.py`:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then visit http://127.0.0.1:8000/

## Where to customize
- `templates/` — page structure and content
- `static/css/style.css` — animations, layout, colors and visual design
- `static/js/main.js` — counters, scroll effects and interactive behavior
- `static/images/` — illustrations and visual assets
- `guide/views.py` — career data and recommendation logic
- `guide/models.py` — database model

## Deployment
The Django backend is suitable for a Python host such as Render. Netlify can be used for a separate frontend/static deployment if the application is later split into frontend and backend services. For the complete Django app, use the included `render.yaml`.
=======
# AI-Career-Guide
I-powered career guidance and interview preparation platform
>>>>>>> 2740320fd88e36b028cf7c8fe223cea4dfea342b
