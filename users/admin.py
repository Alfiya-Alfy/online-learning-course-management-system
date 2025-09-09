from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Roles", {"fields": ("is_instructor","is_student")}),)
    list_display = ("username","email","is_instructor","is_student","is_staff")
