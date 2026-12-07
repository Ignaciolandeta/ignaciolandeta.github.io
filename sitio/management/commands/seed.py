from django.core.management.base import BaseCommand
from sitio.models import Profile, Experience, Education, Course, Skill, Project, Link

SUMMARY = (
    "Senior Management Consultant & Project Leader based in Buenos Aires, Argentina, with 15+ years of experience "
    "in process engineering, quality systems, project management and digital transformation. "
    "Industrial Engineer (University of Buenos Aires) and Full Scholarship recipient at Ajou University, South Korea. "
    "Continuously building technical depth in AI, machine learning, data science and web development "
    "(Python, Django, JavaScript), combining consulting rigor with hands-on delivery."
)

EXPERIENCE = [
    ("Senior Management Consultant & Project Leader", "May 2011 - Present",
     "Leading consulting engagements and project portfolios: project & product management, business and functional analysis, "
     "data analytics, agile methodologies (Scrum) and operational improvement.",
     "sitio/logos/role-consulting.svg"),
    ("Process Engineering (Primary Operations)", "Aug 2009 - May 2011",
     "Process engineering in primary manufacturing operations.",
     "sitio/logos/role-engineering.svg"),
    ("Process & Quality System Analyst", "Aug 2008 - Aug 2009",
     "Process analysis and quality management systems.",
     "sitio/logos/role-quality.svg"),
    ("Elected Board Member - Graduates Council, Industrial Engineering (Volunteering)", "Mar 2017 - Mar 2019",
     "Elected to represent graduates on the Faculty of Engineering Governing Board (UBA). Took part in board sessions and committees, "
     "including the review of the Industrial Engineering curriculum change from the 1986 plan to the 2011 plan.",
     "sitio/logos/fiuba.jpg"),
    ("Member, Tech Community (Volunteering)", "Aug 2021 - Present",
     "Contributing experience in Project & Product Management, Business and Functional analysis, Data analytics, Agile, Scrum, "
     "plus HTML5, CSS3, Python, Django, JavaScript, SQL, QA/Testing and scalability.",
     "sitio/logos/role-tech.svg"),
]

EDUCATION = [
    ("Industrial Engineer", "University of Buenos Aires (UBA) - Faculty of Engineering", "Graduated Dec 2012",
     "Thesis grade 9, featured as a distinguished final project model on the faculty website.",
     "https://registrograduados.siu.edu.ar/consulta.php?ah=st636eb0e2855c29.27299528&ai=registro_dngu||92000001&tcm=popup&cGFyYW1ldHJv=eyJpZF9yZW1pdG8iOiIxMzg3MzAiLCJ0aXBvX3lfZG9jdW1lbnRvIjoiRG9jdW1lbnRvIE5hY2lvbmFsIGRlIElkZW50aWRhZCAzMTE2MzY1NCIsImRvY3VtZW50byI6IjMxMTYzNjU0Iiwibm9tYnJlX2FwZWxsaWRvIjoiTEFOREVUQSwgSUdOQUNJTyIsImFwZWxsaWRvIjoiTEFOREVUQSIsIm5vbWJyZSI6IklHTkFDSU8iLCJmZWNoYV9lZ3Jlc28iOiIyMDEzLTA3LTMxIiwibmFjaW9uYWxpZGFkIjoiQVJHRU5USU5PIiwiaW5zdGl0dWNpb24iOiJVbml2ZXJzaWRhZCBkZSBCdWVub3MgQWlyZXMiLCJ0aXR1bG8iOiJJbmdlbmllcm8gSW5kdXN0cmlhbCIsImlkX3RpcG9fZG9jdW1lbnRvIjoiRE5JIiwic2lzdGVtYSI6InNpY2VyIiwiYmxvY2tjaGFpbiI6ImJsb2NrY2hhaW5fbG9nb19jb2xvci5wbmcifQ%3D%3D&tm=1", "Bachelor of Science (BS) degree",
     "sitio/logos/fiuba.jpg"),
    ("Specialization in Management of New Technologies in Science and Engineering", "Ajou University, South Korea", "2014",
     "Full Scholarship, selected among 2,000+ applicants (20 selected). 360+ hours of full-time in-person study in Suwon.", "", "",
     "sitio/logos/ajou.png"),
    ("Diploma in Artificial Intelligence", "UTN Buenos Aires", "Jul 2026",
     "Statistical foundations & ML, deep learning, computer vision, LLMs, agents.", "", "",
     "sitio/logos/utn-ba.jpg"),
]

# (title, provider, year, credential_url)
COURSES = [
    ("Harvard CS50's Web Programming (Python/Django, SQL, JavaScript, React, APIs, CI/CD)", "Harvard University", "2026", "https://cs50.harvard.edu/certificates/a6c3c82f-6a2f-46f7-b60f-a8eeb9f6a44b"),
    ("Data Science (EDA, Logistic Regression, KNN, SVM, Trees, Random Forest, K-Means, XGBoost, LightGBM, DNN, CNN, Hadoop, Spark)", "UTN Buenos Aires", "2025", "https://validator.centrodeelearning.com/validator/7b6d8d22-0f58-49a6-85d6-efaa3f8a8b52"),
    ("McKinsey Practical Skills Program", "McKinsey & Company", "2025", "https://www.credly.com/badges/92dea651-8e25-40ce-9cce-126f28047a6b/public_url"),
    ("Project Management Expert", "UTN FRBA e-Learning Center", "2024", "https://sceu.frba.utn.edu.ar/e-learning/panel/document/validator/1b2ed3c8-ace3-48d7-afe4-41f8927e8b88"),
    ("Strategy Consulting (case method, market research, financials)", "Boston Consulting Group (BCG)", "2023", "https://forage-uploads-prod.s3.amazonaws.com/completion-certificates/BCG%20/ntTvo6ru6Tq3A2JPq_BCG_wDCfmJLRikiWc3wKb_1688485751453_completion_certificate.pdf"),
    ("Agile in the Banking Industry", "JPMorgan Chase & Co.", "2023", "https://forage-uploads-prod.s3.amazonaws.com/completion-certificates/J.P.%20Morgan/5QiaMtZ4k8ngYKn4D_JPMorgan%20Chase%20&%20Co._SW9hD7J5z4WWpGubZ_1686933833866_completion_certificate.pdf"),
    ("Agile Coach", "UTN FRBA e-Learning Center", "2022", "https://sceu.frba.utn.edu.ar/e-learning/panel/document/validator/a0744034-7515-49ed-b70f-685c5fddcc2c"),
    ("Automate Python ETL Data Analysis (Mito)", "Mito Labs", "2022", "https://www.trymito.io/"),
    ("Trello for Agile, Scrum and Waterfall", "Atlassian", "2022", "https://university.atlassian.com/student/award/V8Av3mDLGx5gLQPjwPtFyzKM"),
    ("Jira Software for Agile Project Management", "Atlassian", "2022", "https://university.atlassian.com/student/award/XjYSwLq9wagat22otyr9Gw1T"),
    ("Product Management", "UTN FRBA e-Learning Center", "2022", "https://sceu.frba.utn.edu.ar/e-learning/panel/document/validator/8de20424-96e3-4a8c-9209-e9a307affc4c"),
    ("Python for Data Analysis (NumPy, Pandas, Matplotlib, Seaborn)", "Faculty of Engineering - UBA", "2022", "https://drive.google.com/file/d/16fBxmjOHS9Xs2mDME7EXdvCJAxat5JpA/view?usp=sharing"),
    ("Master Native English", "Skillademia", "2022", "https://www.udemy.com/certificate/UC-85bd012f-d80b-4d38-b206-159365451064/"),
    ("JavaScript Backend (REST API, NodeJS, Express, MongoDB Atlas)", "Udemy", "2021", "https://www.udemy.com/certificate/UC-b00f8f65-9b9d-48cb-b147-1ab43f688d17/"),
    ("Programming with JavaScript (AJAX, jQuery, AngularJS, NodeJS)", "Fundacion Telefonica", "2021", "https://drive.google.com/file/d/1n0CTfy6rNA_eW8ba3DQXPHVF8j1siRrj/view?usp=sharing"),
    ("Web Design with HTML5 & CSS3", "Fundacion Telefonica", "2021", "https://drive.google.com/file/d/1vqt6tiPxmtNvnSHQQLKtmMIG6Au_6v2R/view?usp=sharing"),
    ("Project Management with Agile and Lean Approaches", "Fundacion Telefonica", "2021", "https://drive.google.com/file/d/1PGttqL8LqwFa8_j3w8wHoUr3Iv9RNDLf/view?usp=sharing"),
    ("Business Case Study Approach in Management Consulting", "TheMindCo", "2021", "https://www.udemy.com/certificate/UC-906b3b69-af50-48a4-ac9c-a1fcc1c64ee2"),
    ("Public Innovation, Digital Transformation and GovTech", "Universidad Austral", "2021", "https://drive.google.com/file/d/16Jriuh6WPyz-8JvvmBjnwJkoD4lsEu_x/view?usp=sharing"),
    ("Agile Software Development", "University of Minnesota", "2020", "https://coursera.org/share/f585ea1b23529f3fdfebd0ed112c68be"),
    ("Digital Immersion Program (Executive DIP)", "Digital House", "2020", "https://drive.google.com/file/d/1D_lFtI2w1yRMdKKPCLJUrocCe7lnI7uD/view?usp=sharing"),
    ("ISO 9001:2015 Certification Course", "Excelencia en Gestion", "2020", "https://drive.google.com/file/d/1cR1l2p2i1yHpg_4xL0ntMBVfd2CQaV1R/view?usp=sharing"),
    ("Scrum Foundations Professional Certificate (SFPC)", "CertiProf", "2020", "https://www.youracclaim.com/badges/4fd2ec39-8481-493b-b410-8bbbd7e57e7a/linked_in"),
    ("The Data Scientist's Toolbox", "Johns Hopkins University", "2020", "https://coursera.org/share/a0c6dc0f6b6aafc207ce4e2cb35b437b"),
    ("Web Development (HTML, CSS, JavaScript)", "University of California, Davis", "2020", "https://coursera.org/share/79fe5b6b3e6e0f2ed4f5a1efb4d5dd8c"),
    ("SQL for Data Science (SQLite)", "University of California, Davis", "2020", "https://coursera.org/share/89af99c313ae54ef883210696fc505c0"),
    ("Scrum Team Building", "Coursera", "2020", "https://coursera.org/share/73bb3e4b27764ebf4432a3d3db30e019"),
    ("Data Analytics with Power BI", "Coursera", "2020", "https://coursera.org/share/6d5ba3195b81f0b5338de98cc0298b5d"),
    ("AI in Power BI", "Coursera", "2020", "https://coursera.org/share/bc3141372704620375aefb94918d8d0c"),
    ("Power BI Desktop Complete Course", "Coursera", "2020", "https://coursera.org/share/aaacd80c96f58c4cc51258841ae00b40"),
    ("Visualizing Data with Tableau", "Coursera", "2020", "https://coursera.org/share/4934fef9ec0bf80246fb4d6d8f453198"),
    ("Analyzing and Visualizing Data with Power BI", "Coursera", "2020", "https://coursera.org/share/53149c8c72a0e103d090ad01e2da082e"),
    ("Manipulating Data with SQL", "Coursera", "2020", "https://coursera.org/share/3a25924569d762dc27b9fdea463b21d3"),
    ("IELTS Academic Test Preparation", "edX", "2019", "https://www.edx.org/learn/test-prep/the-university-of-queensland-ielts-academic-test-preparation"),
    ("Industry 4.0 - 2nd International Congress", "Universidad Austral", "2019", "https://industria40arg.com.ar/"),
    ("Lean Six Sigma", "Universidad Austral", "2019", "https://drive.google.com/file/d/139OSA_uOuMdvK9bVWIkrtlxD5mr8Fl8-/view?usp=sharing"),
    ("PMP Certification Course (Project Management Professional)", "PMvalue", "2013", "https://drive.google.com/file/d/1XkcfTdUrNV3ZVlMHayKkbXY8dejiQXRM/view?usp=sharing"),
    ("B2 First - Cambridge English Qualifications", "Cambridge English", "2003", "https://drive.google.com/file/d/1ffMvHljC-vUNTE5rkSPaOWtPaQ8tpvDa/view?usp=sharing"),
]

SKILLS = {
    "Consulting & Leadership": ["Management Consulting", "Project Leadership", "Strategy", "Problem Solving", "Communication", "Stakeholder Management"],
    "Project & Product": ["Project Management", "Product Management", "PMP", "Scrum", "Agile", "Waterfall", "Lean Six Sigma", "Business Analysis", "Functional Analysis", "ISO 9001"],
    "Data & AI": ["Python", "SQL", "Pandas / NumPy", "Machine Learning", "Deep Learning", "Computer Vision", "LLMs & Agents", "Power BI", "Tableau", "Spark / Hadoop"],
    "Web Development": ["Django", "JavaScript", "React", "HTML5 / CSS3", "NodeJS", "REST APIs", "Git", "QA / Testing", "CI/CD"],
    "Languages": ["Spanish (native)", "English (B2 First, IELTS prep)"],
}


PROVIDER_LOGOS = {
    "Harvard University": "sitio/logos/harvard.jpg",
    "UTN Buenos Aires": "sitio/logos/utn-ba.jpg",
    "McKinsey & Company": "sitio/logos/mckinsey.jpg",
    "UTN FRBA e-Learning Center": "sitio/logos/utn-elearning.jpg",
    "Boston Consulting Group (BCG)": "sitio/logos/bcg.jpg",
    "JPMorgan Chase & Co.": "sitio/logos/jpmorgan.jpg",
    "Mito Labs": "sitio/logos/mito.jpg",
    "Atlassian": "sitio/logos/atlassian.jpg",
    "Faculty of Engineering - UBA": "sitio/logos/fiuba.jpg",
    "Skillademia": "sitio/logos/skillademia.jpg",
    "Udemy": "sitio/logos/udemy.jpg",
    "Fundacion Telefonica": "sitio/logos/telefonica.jpg",
    "TheMindCo": "sitio/logos/themindco.jpg",
    "Universidad Austral": "sitio/logos/austral-ing.jpg",
    "University of Minnesota": "sitio/logos/minnesota.jpg",
    "Digital House": "sitio/logos/digitalhouse.jpg",
    "Excelencia en Gestion": "sitio/logos/excelencia.jpg",
    "CertiProf": "sitio/logos/certiprof.jpg",
    "Johns Hopkins University": "sitio/logos/jhu.jpg",
    "University of California, Davis": "sitio/logos/ucdavis.jpg",
    "Coursera": "sitio/logos/coursera.jpg",
    "edX": "sitio/logos/edx.jpg",
    "PMvalue": "sitio/logos/pmvalue.jpg",
    "Cambridge English": "sitio/logos/cambridge.jpg",
}

COURSE_LOGO_OVERRIDES = {
    "Public Innovation, Digital Transformation and GovTech": "sitio/logos/austral-gob.jpg",
}

SKILL_LOGOS = {
    "Python": "sitio/logos/tech-python.svg",
    "SQL": "sitio/logos/tech-sql.svg",
    "Pandas / NumPy": "sitio/logos/tech-pandas.svg",
    "Power BI": "sitio/logos/tech-powerbi.svg",
    "Tableau": "sitio/logos/tech-tableau.svg",
    "Spark / Hadoop": "sitio/logos/tech-spark.svg",
    "Django": "sitio/logos/tech-django.svg",
    "JavaScript": "sitio/logos/tech-javascript.svg",
    "React": "sitio/logos/tech-react.svg",
    "HTML5 / CSS3": "sitio/logos/tech-html5.svg",
    "NodeJS": "sitio/logos/tech-nodejs.svg",
    "Git": "sitio/logos/tech-git.svg",
}


class Command(BaseCommand):
    help = "Load personal profile data (idempotent)."

    def handle(self, *args, **opts):
        for m in (Experience, Education, Course, Skill, Link):
            m.objects.all().delete()
        Profile.objects.all().delete()
        Profile.objects.create(
            name="Ignacio Landeta",
            headline="Senior Management Consultant & Project Leader",
            summary=SUMMARY, location="Buenos Aires, Argentina")
        for i, (r, p, d, lg) in enumerate(EXPERIENCE):
            Experience.objects.create(role=r, period=p, description=d, logo=lg, order=i)
        for i, (deg, inst, per, d, u, ul, lg) in enumerate(EDUCATION):
            Education.objects.create(degree=deg + ("" if not d else f" - {d}"), institution=inst, period=per, url=u, url_label=ul, logo=lg, order=i)
        for i, (t, pr, y, u) in enumerate(COURSES):
            lg = COURSE_LOGO_OVERRIDES.get(t, PROVIDER_LOGOS.get(pr, ""))
            Course.objects.create(title=t, provider=pr, year=y, url=u, logo=lg, order=i)
        for cat, items in SKILLS.items():
            for i, s in enumerate(items):
                Skill.objects.create(name=s, category=cat, logo=SKILL_LOGOS.get(s, ""), order=i)
        links = [
            ("LinkedIn", "https://ar.linkedin.com/in/ignacio-landeta-08b05834", "sitio/logos/tech-linkedin.svg", "connect", 0),
            ("PMI", "https://community.pmi.org/profile/ignaciolandeta", "sitio/logos/tech-pmi.svg", "connect", 1),
            ("GitHub", "https://github.com/Ignaciolandeta?tab=projects", "sitio/logos/tech-github.svg", "skills", 0),
            ("YouTube", "https://www.youtube.com/@ignaciolandeta-techenginee7664", "sitio/logos/tech-youtube.svg", "skills", 1),
        ]
        for label, url, logo, section, order in links:
            Link.objects.create(label=label, url=url, logo=logo, section=section, order=order)
        self.stdout.write("Loaded.")
