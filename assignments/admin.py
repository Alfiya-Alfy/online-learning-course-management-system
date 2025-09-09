from django.contrib import admin
from .models import Assignment, Submission
@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ("title","course","due_date"); search_fields = ("title","course__title")
@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("assignment","student","submitted_at"); search_fields = ("assignment__title","student__username")
