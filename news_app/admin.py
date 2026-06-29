from django.contrib import admin
from . import models
# Register your models here.

# admin.site.register(models.Category)
# admin.site.register(models.News)


@admin.register(models.Category)
class adminCategory(admin.ModelAdmin):
    list_display = ["id", "name"]


@admin.register(models.News)
class adminNews(admin.ModelAdmin):
    list_display = ["id", "title", "category", "created_time", "status"]
    list_filter = ["id", "title", "status"]
    search_fields = ['title']
    prepopulated_fields = {"slug": ("title",)}