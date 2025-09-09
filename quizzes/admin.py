# from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import Quiz, Question, Choice, QuizAttempt, Answer

admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(Choice)
admin.site.register(QuizAttempt)
admin.site.register(Answer)
