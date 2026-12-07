from django.contrib.staticfiles import finders
from django.core.management import call_command
from django.test import TestCase


class InicioViewTests(TestCase):
    def setUp(self):
        call_command("seed")

    def test_skills_and_connect_links_render_with_official_logos(self):
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        html = res.content.decode("utf-8")

        skills_block = html.split('id="skills"', 1)[1].split('id="education"', 1)[0]
        self.assertIn("https://github.com/Ignaciolandeta?tab=projects", skills_block)
        self.assertIn("sitio/logos/tech-github.svg", skills_block)
        self.assertIn("https://www.youtube.com/@ignaciolandeta-techenginee7664", skills_block)
        self.assertIn("sitio/logos/tech-youtube.svg", skills_block)

        connect_block = html.split('id="contact"', 1)[1]
        self.assertIn("https://ar.linkedin.com/in/ignacio-landeta-08b05834", connect_block)
        self.assertIn("sitio/logos/tech-linkedin.svg", connect_block)
        self.assertIn("https://community.pmi.org/profile/ignaciolandeta", connect_block)
        self.assertIn("sitio/logos/tech-pmi.svg", connect_block)

        for logo in (
            "sitio/logos/tech-github.svg",
            "sitio/logos/tech-youtube.svg",
            "sitio/logos/tech-linkedin.svg",
            "sitio/logos/tech-pmi.svg",
        ):
            self.assertIsNotNone(finders.find(logo), f"Missing static logo: {logo}")

    def test_build_static_exports_complete_bundle(self):
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as tmp:
            call_command("build_static", output=tmp)
            out = Path(tmp)
            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / ".nojekyll").is_file())
            self.assertTrue((out / "static/sitio/logos/tech-pmi.svg").is_file())
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertNotIn('"/static/', html)
            self.assertIn('"static/sitio/profile.jpg"', html)
