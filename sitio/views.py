from itertools import groupby
from django.shortcuts import render
from .models import Profile, Experience, Education, Course, Skill, Project, Link


CATEGORY_LOGOS = {
    "Consulting & Leadership": "sitio/logos/cat-consulting.svg",
    "Project & Product": "sitio/logos/cat-product.svg",
    "Data & AI": "sitio/logos/cat-data.svg",
    "Web Development": "sitio/logos/cat-web.svg",
    "Languages": "sitio/logos/cat-languages.svg",
}


def inicio(request):
    skills = Skill.objects.all()
    skill_groups = [
        {
            "category": cat or "Skills",
            "logo": CATEGORY_LOGOS.get(cat, "sitio/logos/cat-product.svg"),
            "items": list(items),
        }
        for cat, items in groupby(skills, key=lambda s: s.category)
    ]
    return render(request, "sitio/inicio.html", {
        "profile": Profile.objects.first(),
        "experiences": Experience.objects.all(),
        "education": Education.objects.all(),
        "courses": Course.objects.all(),
        "skill_groups": skill_groups,
        "skill_links": Link.objects.filter(section="skills"),
        "projects": Project.objects.all(),
        "links": Link.objects.filter(section="connect"),
    })
