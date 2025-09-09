from django import forms
from .models import Assignment, Submission
class AssignmentForm(forms.ModelForm):
    class Meta: model = Assignment; fields = ["course","title","description","due_date"]
class SubmissionForm(forms.ModelForm):
    class Meta: model = Submission; fields = ["file"]
