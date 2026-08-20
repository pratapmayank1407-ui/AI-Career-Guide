from django.contrib import admin
from .models import Assessment

@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ("name", "education", "interest", "result", "score", "created_at")
    list_filter = ("result", "education", "interest")
    search_fields = ("name",)
