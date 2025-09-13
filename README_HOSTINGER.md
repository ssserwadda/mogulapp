# MogulApp (Django Rentals Management)

A minimal, production-ready Django project for managing rental properties, built for PostgreSQL and deployable on Hostinger.

## Features
- Properties & Units
- Tenants
- Leases
- Payments
- Maintenance Work Orders
- Simple dashboard, Django Admin enabled
- Static files served via WhiteNoise

## Quickstart (Local)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.sample .env  # and edit values
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
python manage.py runserver
```

## Deploy to Hostinger (hPanel Python App)
1. In **hPanel → Advanced → Python App**, create a new Python application.
2. Set **Application root** to the folder where you'll upload this project (e.g., `/home/USER/domains/YOURDOMAIN/public_html/mogulapp`).
3. Set **Application startup file** to `passenger_wsgi.py`.
4. Set **Application entry point** to `application`.
5. Upload the project files to the application root (via File Manager or SFTP).
6. In the app console (or via SSH), create a venv and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
7. Copy `.env.sample` to `.env` and set `SECRET_KEY`, `ALLOWED_HOSTS`, and your Postgres credentials.
8. Run initial setup:
   ```bash
   python manage.py migrate
   python manage.py collectstatic --noinput
   python manage.py createsuperuser
   ```
9. In hPanel, **Restart** the Python application.

> Note: Ensure your PostgreSQL server is reachable from Hostinger and that the firewall allows connections. Use your DB host/port in `.env`.

## Common Env Vars
- `DEBUG=False`
- `ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com`
- `POSTGRES_DB, POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST, POSTGRES_PORT`
- `TIME_ZONE=Africa/Johannesburg`

## Useful Admin
Go to `/admin` to add properties, units, tenants, leases, etc.

## Next Steps
- Add permissions & roles.
- Add CRUD forms & validations.
- Add reports (occupancy, revenue).
- Integrate payments gateway (Mobile Money/Bank).
