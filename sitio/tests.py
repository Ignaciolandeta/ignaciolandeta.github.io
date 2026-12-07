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
            self.assertTrue((out / "static/sitio/industries/industry_oil_gas.png").is_file())
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertNotIn('"/static/', html)
            self.assertIn('"static/sitio/profile.jpg"', html)
            self.assertIn('"static/sitio/industries/industry_automotive_assembly.png"', html)

    def test_projects_and_clients_section_and_anonymization(self):
        from sitio.models import Industry, Engagement

        self.assertEqual(Industry.objects.count(), 8)
        self.assertEqual(Engagement.objects.count(), 16)

        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        html = res.content.decode("utf-8")

        # Sequential section numbering & top nav
        self.assertIn('<a href="#projects-clients"><span>03</span>Projects &amp; Clients</a>', html)
        self.assertIn("03 // Industry Impact", html)
        self.assertIn("04 // Capabilities Matrix", html)
        self.assertIn("05 // Academic Foundation", html)
        self.assertIn("06 // Verified Credentials", html)
        self.assertIn("07 // Initiate Connection", html)

        # All 8 industry images exist in staticfiles and render in HTML
        for img in (
            "sitio/industries/industry_automotive_assembly.png",
            "sitio/industries/industry_cpg_manufacturing.png",
            "sitio/industries/industry_agriculture_agribusiness.png",
            "sitio/industries/industry_travel_logistics_infrastructure.png",
            "sitio/industries/industry_financial_services.png",
            "sitio/industries/industry_oil_gas.png",
            "sitio/industries/industry_public_sector_govtech.png",
            "sitio/industries/industry_telecom_tech_innovation.png",
        ):
            self.assertIsNotNone(finders.find(img), f"Missing industry PNG: {img}")
            self.assertIn(img, html)

        # Every industry card and modal panel is present
        self.assertEqual(html.count('class="card reveal ind-card"'), 8)
        self.assertEqual(html.count("data-industry-panel="), 8)
        self.assertEqual(html.count('class="eng-card"'), 16)
        self.assertIsNotNone(finders.find("sitio/industries/shale-gas-vaca-muerta.jpg"))
        oilgas_panel = html.split('data-industry-panel="oil-gas"', 1)[1].split('data-industry-panel="public-sector-govtech"', 1)[0]
        self.assertIn("sitio/industries/shale-gas-vaca-muerta.jpg", oilgas_panel)
