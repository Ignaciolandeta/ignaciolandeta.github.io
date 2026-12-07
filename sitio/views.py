import re
from itertools import groupby
from django.shortcuts import render
from django.utils.html import escape
from django.utils.safestring import mark_safe
from .models import Profile, Experience, Education, Course, Skill, Project, Industry, Link


CATEGORY_LOGOS = {
    "Consulting & Leadership": "sitio/logos/cat-consulting.svg",
    "Project & Product": "sitio/logos/cat-product.svg",
    "Data & AI": "sitio/logos/cat-data.svg",
    "Web Development": "sitio/logos/cat-web.svg",
    "Languages": "sitio/logos/cat-languages.svg",
}


def _rich_inline(text: str) -> str:
    escaped = escape(text or "")
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*(.+?)\*", r"<em>\1</em>", escaped)
    return mark_safe(escaped)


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

    industries = []
    total_engagements = 0
    for idx, ind in enumerate(Industry.objects.prefetch_related("engagements").all(), start=1):
        eng_items = []
        for eng in ind.engagements.all():
            eng_items.append({
                "client_profile": eng.client_profile,
                "role_html": _rich_inline(eng.role),
                "objectives_html": _rich_inline(eng.objectives),
                "achievements_html": [_rich_inline(a) for a in eng.achievements],
                "tags": eng.tags,
                "image": eng.image,
                "image_caption": eng.image_caption,
            })
        total_engagements += len(eng_items)
        search_parts = [ind.name, ind.description]
        for eng in ind.engagements.all():
            search_parts.extend([eng.client_profile, eng.role, eng.objectives, *eng.achievements, *eng.tags])
        industries.append({
            "index": f"{idx:02d}",
            "slug": ind.slug,
            "name": ind.name,
            "short_name": ind.short_name or ind.name,
            "sector_group": ind.sector_group,
            "description": ind.description,
            "image": ind.image,
            "icon_key": ind.icon_key,
            "engagement_count": len(eng_items),
            "engagements": eng_items,
            "search_text": " ".join(search_parts).lower(),
        })

    return render(request, "sitio/inicio.html", {
        "profile": Profile.objects.first(),
        "experiences": Experience.objects.all(),
        "industries": industries,
        "total_engagements": total_engagements,
        "education": Education.objects.all(),
        "courses": Course.objects.all(),
        "skill_groups": skill_groups,
        "skill_links": Link.objects.filter(section="skills"),
        "projects": Project.objects.all(),
        "links": Link.objects.filter(section="connect"),
    })
