from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm
def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_instructor = form.cleaned_data.get("is_instructor")
            user.is_student = not user.is_instructor
            user.save()
            login(request,user)
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request,"registration/signup.html",{"form":form})
