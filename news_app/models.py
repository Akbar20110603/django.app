from django.db import models
from django.utils import timezone
from django.utils.text import slugify
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class News(models.Model):

    class Status(models.TextChoices):
        Draft = "Dr", "Draft"
        Published = "Pb", "Published"

    title = models.CharField(max_length=255)
    body  = models.TextField()
    slug = models.SlugField(max_length=150)
    image = models.ImageField(upload_to='news/images')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    published_time = models.DateTimeField(default=timezone.now)
    created_time = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_time']
    update_time = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=2, choices=Status.choices, default=Status.Draft)


    def __str__(self):
        return self.title


