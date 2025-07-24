from django.contrib import admin

from .models import Group


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ("name", "deleted_at", "created_at")
    list_filter = ("deleted_at",)
    search_fields = ("name",)
