from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=120)
    headline = models.CharField(max_length=200)
    summary = models.TextField(blank=True)
    location = models.CharField(max_length=120, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name


class Experience(models.Model):
    """Role without company name."""
    role = models.CharField(max_length=160)
    period = models.CharField(max_length=60, blank=True, help_text="e.g. 2019 - Present")
    description = models.TextField(blank=True)
    logo = models.CharField(max_length=200, blank=True, help_text="Static path, e.g. sitio/logos/fiuba.jpg")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.role


class Education(models.Model):
    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=200, blank=True)
    period = models.CharField(max_length=60, blank=True)
    url = models.URLField(max_length=1000, blank=True)
    url_label = models.CharField(max_length=100, blank=True)
    logo = models.CharField(max_length=200, blank=True, help_text="Static path, e.g. sitio/logos/fiuba.jpg")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.degree


class Course(models.Model):
    title = models.CharField(max_length=200)
    provider = models.CharField(max_length=200, blank=True)
    year = models.CharField(max_length=10, blank=True)
    url = models.URLField(max_length=500, blank=True, help_text="Credential URL")
    logo = models.CharField(max_length=200, blank=True, help_text="Static path, e.g. sitio/logos/harvard.jpg")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Skill(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100, blank=True, help_text="e.g. Strategy, Tools")
    logo = models.CharField(max_length=200, blank=True, help_text="Optional tech icon static path")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["category", "order"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    url = models.URLField(blank=True)
    logo = models.CharField(max_length=200, blank=True, help_text="Optional project logo static path")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Link(models.Model):
    SECTION_CHOICES = [
        ("connect", "Connect"),
        ("skills", "Skills"),
    ]
    label = models.CharField(max_length=60, help_text="LinkedIn, PMI, GitHub, YouTube...")
    url = models.URLField()
    logo = models.CharField(max_length=200, blank=True, help_text="Optional link icon static path")
    section = models.CharField(max_length=20, choices=SECTION_CHOICES, default="connect")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["section", "order"]

    def __str__(self):
        return f"{self.label} ({self.section})"
