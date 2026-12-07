from django.contrib import admin
from .models import Profile, Experience, Education, Course, Skill, Project, Industry, Engagement, Link

for m in (Profile, Experience, Education, Course, Skill, Project, Industry, Engagement, Link):
    admin.site.register(m)
