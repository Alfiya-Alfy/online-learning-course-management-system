from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework.routers import DefaultRouter
from courses.api import CourseViewSet, EnrollmentViewSet
from assignments.api import AssignmentViewSet, SubmissionViewSet
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register(r"courses", CourseViewSet, basename="api-courses")
router.register(r"enrollments", EnrollmentViewSet, basename="api-enrollments")
router.register(r"assignments", AssignmentViewSet, basename="api-assignments")
router.register(r"submissions", SubmissionViewSet, basename="api-submissions")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("users/", include("users.urls")),
    path("", TemplateView.as_view(template_name="home.html"), name="home"),
    path("courses/", include("courses.urls")),
    path("assignments/", include("assignments.urls")),
    path("api/", include(router.urls)),
    path("api/auth/token/", obtain_auth_token, name="api-token"),
    path("quizzes/", include("quizzes.urls")),

]
