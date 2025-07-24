from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("id", "group", "user", "created_at", "deleted_at")
    search_fields = ("content",)
    list_filter = ("group", "user", "deleted_at")
