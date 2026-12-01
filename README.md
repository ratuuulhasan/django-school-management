# Django School Management

A Django practice project for school management, with school records and authentication handled by separate Django apps.

## Project layout

- [Schoolapp/](Schoolapp/) — school models, views, serializers, and routes.
- [Account/](Account/) — account and authentication code.
- [School/](School/) — project settings and top-level URL configuration.
- [template/](template/) and [static/](static/) — page templates and frontend assets.

## Run locally

Create and activate a Python virtual environment. From the repository root, run:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open [localhost:8000](http://127.0.0.1:8000/). See [School/urls.py](School/urls.py) for the top-level routes. Migrations update the configured local database, so work from a local copy if you want to preserve the repository’s bundled SQLite file.
