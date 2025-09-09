# from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Quiz, Question, Choice, QuizAttempt, Answer

@login_required
def take_quiz(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)

    if request.method == "POST":
        attempt = QuizAttempt.objects.create(quiz=quiz, student=request.user)
        score = 0
        for q in quiz.questions.all():
            choice_id = request.POST.get(str(q.id))
            if choice_id:
                choice = Choice.objects.get(id=choice_id)
                Answer.objects.create(attempt=attempt, question=q, choice=choice)
                if choice.is_correct:
                    score += 1
        attempt.score = score
        attempt.save()
        return redirect("quizzes:result", pk=attempt.pk)

    return render(request, "quizzes/take_quiz.html", {"quiz": quiz})


@login_required
def quiz_result(request, pk):
    attempt = get_object_or_404(QuizAttempt, pk=pk, student=request.user)
    return render(request, "quizzes/quiz_result.html", {"attempt": attempt})



def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, "quizzes/quiz_list.html", {"quizzes": quizzes})
