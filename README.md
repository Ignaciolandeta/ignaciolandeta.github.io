# Personal website (Lusion · Devin AI edition)

Django + SQLite personal site with an interactive WebGL design inspired by Lusion's Devin AI showcase.

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py seed
.\.venv\Scripts\python manage.py runserver 8081
```
Open http://127.0.0.1:8081. Edit content in `/admin/` (after `createsuperuser`) or in `sitio/management/commands/seed.py`.

## Static export / GitHub Pages
```powershell
.\.venv\Scripts\python manage.py build_static
```
Pushing to `main` triggers `.github/workflows/deploy.yml` to build and publish `dist/` to GitHub Pages (`https://ignaciolandeta.github.io`).
