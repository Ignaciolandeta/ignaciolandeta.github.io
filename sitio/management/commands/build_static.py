import re
import shutil
from pathlib import Path

from django.contrib.staticfiles import finders
from django.core.management.base import BaseCommand, CommandError
from django.test import RequestFactory

from sitio.models import Profile
from sitio.views import inicio


class Command(BaseCommand):
    help = "Export the site as static HTML + assets into dist/ for GitHub Pages."

    def add_arguments(self, parser):
        parser.add_argument(
            "--output",
            default="dist",
            help="Output directory for the static site (default: dist).",
        )

    def handle(self, *args, **options):
        if not Profile.objects.exists():
            raise CommandError("No Profile found in database. Run `python manage.py seed` first.")

        out_dir = Path(options["output"]).resolve()
        if out_dir.exists():
            shutil.rmtree(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        request = RequestFactory().get("/")
        response = inicio(request)
        if response.status_code != 200:
            raise CommandError(f"Unexpected status code rendering inicio: {response.status_code}")

        html = response.content.decode("utf-8")
        # Make static asset URLs relative so the build works on root domains and subpaths alike.
        html = html.replace('"/static/', '"static/').replace("'/static/", "'static/")

        (out_dir / "index.html").write_text(html, encoding="utf-8")
        (out_dir / ".nojekyll").write_text("", encoding="utf-8")

        copied = 0
        for finder in finders.get_finders():
            for rel_path, storage in finder.list([]):
                rel_norm = rel_path.replace("\\", "/")
                if not rel_norm.startswith("sitio/"):
                    continue
                src = Path(storage.path(rel_path))
                dst = out_dir / "static" / rel_norm
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                copied += 1

        # Verify every static asset referenced in index.html exists in the output directory.
        referenced = set(re.findall(r"""(?:src|href)=["'](static/[^"'?#]+)""", html))
        missing = [ref for ref in sorted(referenced) if not (out_dir / ref).is_file()]
        if missing:
            raise CommandError(f"Missing static assets in export: {', '.join(missing)}")

        self.stdout.write(
            self.style.SUCCESS(
                f"Static site exported to {out_dir} (index.html + {copied} static files, {len(referenced)} verified references)."
            )
        )
