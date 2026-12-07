# Project context: personal website - Lusion / Devin AI edition (Ignacio Landeta)

## Stack
- Django 6 + SQLite. Project package: `config`. Main app: `sitio`.
- Single-page site rendered from `sitio/templates/sitio/inicio.html`; data comes from models in `sitio/models.py`.
- Profile data is loaded with `python manage.py seed` (`sitio/management/commands/seed.py`). Re-running it replaces profile data.

## Decisions (do not change without asking)
- Design: inspired by https://lusion.co/projects/devin_ai (immersive dark space/cyber canvas, interactive WebGL 3D neural/particle field, electric cyan & indigo-violet accents, geometric display + technical monospace typography, smooth choreographed scroll reveals, magnetic/glow micro-interactions). Keep it.
- Site language: English. Chat with the user in Spanish.
- Never show employer/company names for work experience (roles and periods only). Academic institutions and certification issuers are OK.
- Do not include third-party recommendations, credential IDs, or profile analytics.
- Profile photo: `sitio/static/sitio/profile.jpg` (hero avatar) and official logos in `sitio/static/sitio/logos/`.

## Commands (Windows / PowerShell)
- Run: `.\.venv\Scripts\python manage.py runserver 8081` (port 8000 is blocked on this machine; 8081 allows running alongside the Linear edition on 8080). Restart the server after adding new static folders.
- Migrate: `.\.venv\Scripts\python manage.py makemigrations; .\.venv\Scripts\python manage.py migrate`
- Admin: `/admin/` (create user with `createsuperuser`).

## Pending
- Add YouTube and GitHub links (`Link` model).
- Add richer descriptions to the experience entries.
