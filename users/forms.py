from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
class SignUpForm(UserCreationForm):
    is_instructor = forms.BooleanField(required=False, initial=False, label="Register as Instructor")
    class Meta:
        model = CustomUser
        fields = ("username","email","is_instructor")
