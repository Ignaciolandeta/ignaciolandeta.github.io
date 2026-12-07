# Project context: personal website - Lusion / Devin AI edition (Ignacio Landeta)

## Stack
- Django 6 + SQLite. Project package: `config`. Main app: `sitio`.
- Single-page site rendered from `sitio/templates/sitio/inicio.html`; data comes from models in `sitio/models.py`.
- Profile data source of truth: `sitio/management/commands/seed.py` (`python manage.py seed` replaces profile data and is executed during GitHub Pages CI builds).
- Industry portfolio (`Industry` & `Engagement` models in `sitio/models.py`): 8 McKinsey-style industries and 16 strictly anonymized client engagements rendered in `#projects-clients` (`03 // Industry Impact`) with editorial 16:9 PNG imagery in `sitio/static/sitio/industries/` and an interactive case-study drawer.
- External links (`Link` model, filtered by `section`):
  - `skills`: GitHub (`tech-github.svg`) and YouTube (`tech-youtube.svg`) in the `#skills` sticky rail.
  - `connect`: LinkedIn (`tech-linkedin.svg`) and PMI (`tech-pmi.svg`) in the `#contact` section.
- Static exporter: `python manage.py build_static` (`sitio/management/commands/build_static.py`) exports `dist/` (`index.html`, `static/sitio/...`, `.nojekyll`) with relative asset paths and verifies all referenced static files.

## Decisions (do not change without asking)
- Design: inspired by https://lusion.co/projects/devin_ai (immersive dark space/cyber canvas, interactive WebGL 3D neural/particle field, electric cyan & indigo-violet accents, geometric display + technical monospace typography, smooth choreographed scroll reveals, magnetic/glow micro-interactions). Keep it.
- Site language: English. Chat with the user in Spanish.
- Never show employer/company names for work experience (roles and periods only). Academic institutions and certification issuers are OK.
- Do not include third-party recommendations, credential IDs, or profile analytics.
- Profile photo: `sitio/static/sitio/profile.jpg` (hero avatar) and official logos in `sitio/static/sitio/logos/`.

## Commands (Windows / PowerShell)
- Run locally: `.\.venv\Scripts\python manage.py runserver 8081` (port 8000 is blocked on this machine; 8081 allows running alongside the Linear edition on 8080). Restart the server after adding new static folders.
- Migrate & seed: `.\.venv\Scripts\python manage.py makemigrations; .\.venv\Scripts\python manage.py migrate; .\.venv\Scripts\python manage.py seed`
- Test & static build check: `.\.venv\Scripts\python manage.py test; .\.venv\Scripts\python manage.py build_static`
- Admin: `/admin/` (create user with `createsuperuser`; note that production builds use `seed.py`, so persist content changes in `seed.py`).

## Deployment & Git Remotes (branch `main`)
- Live site: https://ignaciolandeta.github.io/ (deployed automatically via `.github/workflows/deploy.yml` on push to `main`).
- `origin` (production): `https://github.com/Ignaciolandeta/ignaciolandeta.github.io.git`
- `backup` (backup repo): `https://github.com/Ignaciolandeta/webpersonal-lusion-WebGL-backup.git`
- Workflow for future changes: edit code/`seed.py` → run `manage.py test` → commit on `main` → `git push origin main` and `git push backup main`.

## Pending
- Add richer descriptions to the experience entries.
