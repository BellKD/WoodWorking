from django.db import models
from .constanta import NULLABLE


class Category(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='categories/')
    description = models.TextField(**NULLABLE)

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

    def __str__(self):
        return self.title
