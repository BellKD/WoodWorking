from django.db import models
from django.utils.text import slugify
from .constanta import NULLABLE


class Category(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True, null=True)
    image = models.ImageField(upload_to='categories/')
    short_description = models.TextField(blank=True, null=True)  # описание для главной
    full_description = models.TextField(blank=True, null=True)  # описание для детальной
    duration_location = models.CharField(
        max_length=100,
        **NULLABLE,

    )

    def save(self, force_insert=False, force_update=False):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(force_insert=force_insert, force_update=force_update)

    def __str__(self):
        return self.title


class CategoryImage(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='categories/gallery/')

    def __str__(self):
        return f"Image for {self.category.title}"


class Performance(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='performances/')
    description = models.TextField(**NULLABLE)

    def __str__(self):
        return self.title


class Instructor(models.Model):
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='instructors/')
    description = models.TextField(**NULLABLE)

    def __str__(self):
        return self.name
