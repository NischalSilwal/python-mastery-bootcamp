from django.contrib import admin
from .models import Assignment


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "course",
        "subject_teacher",
        "due_date",
        "status",
        "created_at",
        "updated_at",
    )
    list_filter = ("status", "course")
    search_fields = ("title", "course", "subject_teacher", "description")
    ordering = ("-created_at",)
