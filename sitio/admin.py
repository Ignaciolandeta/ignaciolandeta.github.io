from django.contrib import admin
from .models import Profile, Experience, Education, Course, Skill, Project, Link

for m in (Profile, Experience, Education, Course, Skill, Project, Link):
    admin.site.register(m)
