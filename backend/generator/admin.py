from django.contrib import admin
from .models import People


@admin.register(People)
class PeopleAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "role", "title", "kit", "created_at")
    list_filter = ("role", "created_at")
    search_fields = ("name", "email", "title")
