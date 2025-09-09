from django.db import models
from django.urls import reverse   
from django.conf import settings
from courses.models import Course
class Assignment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="assignments")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)
    def __str__(self): return f"{self.course.title} - {self.title}"
    def get_absolute_url(self):
        return reverse("assignments:detail", kwargs={"pk": self.pk})
class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    file = models.FileField(upload_to="submissions/", null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.student} -> {self.assignment}"
