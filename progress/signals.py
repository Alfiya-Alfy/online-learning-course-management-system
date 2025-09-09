from django.db.models.signals import post_save
from django.dispatch import receiver
from assignments.models import Submission
from quizzes.models import QuizAttempt
from .models import Progress

def update_progress(student, course):
    total_items = course.assignments.count() + course.quizzes.count()
    completed = 0

    # Count submitted assignments
    completed += Submission.objects.filter(student=student, assignment__course=course).count()

    # Count completed quizzes
    completed += QuizAttempt.objects.filter(student=student, quiz__course=course).count()

    percent = (completed / total_items) * 100 if total_items > 0 else 0

    progress, _ = Progress.objects.get_or_create(student=student, course=course)
    progress.progress_percent = percent
    progress.save()

@receiver(post_save, sender=Submission)
def update_on_submission(sender, instance, created, **kwargs):
    if created:
        update_progress(instance.student, instance.assignment.course)

@receiver(post_save, sender=QuizAttempt)
def update_on_quiz(sender, instance, created, **kwargs):
    if created:
        update_progress(instance.student, instance.quiz.course)
