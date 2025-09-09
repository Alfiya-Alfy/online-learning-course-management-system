from django.urls import path
from . import views

app_name = "quizzes"

urlpatterns = [
    path("<int:pk>/take/", views.take_quiz, name="take"),
    path("result/<int:pk>/", views.quiz_result, name="result"),
    path("", views.quiz_list, name="quiz_list"),
]
