# Blissful Abodes

Responsive Flask hotel-booking project. Phase 1 contains the project skeleton, sample room catalogue, and responsive presentation pages. Account, booking, dashboard, and AWS screens are demo UI and are not yet connected to persistent data.

## Run locally (Python 3.10+)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:FLASK_APP = "app.py"
flask run --debug
```

Open http://127.0.0.1:5000. Room photos and Bootstrap assets are served from CDNs and need an internet connection.

## Main files

- `app.py`: Flask routes and sample room data.
- `config.py`: environment based Flask settings.
- `templates/`: Jinja pages and shared components.
- `static/css/style.css`: responsive hotel theme.
- `static/js/script.js`: navigation, filters, date estimates, and demo form behavior.
- `services/` and `routes/`: module locations for planned backend phases.

## Phases

1. Project structure and frontend (current).
2. Authentication, secure sessions, CSRF, profiles.
3. DynamoDB schema and data access.
4. Date-aware booking and reservation locking.
5. SNS, role dashboards, analytics.
6. Tests, IAM, and EC2 deployment with Gunicorn, Nginx, HTTPS, and CloudWatch.

This scaffold is for local demonstration, not production deployment. Do not commit secrets or AWS credentials. The production plan uses environment configuration and EC2 instance roles. No payment processing is included.
