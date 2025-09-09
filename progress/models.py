from django.db import models
from django.conf import settings
from courses.models import Course

class Progress(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    progress_percent = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.student.username} - {self.course.title}: {self.progress_percent}%"
