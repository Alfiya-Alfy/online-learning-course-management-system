from django.urls import path
from . import views
app_name = "courses"
urlpatterns = [
    path("", views.CourseListView.as_view(), name="list"),
    path("create/", views.CourseCreateView.as_view(), name="create"),
    path("<int:pk>/", views.CourseDetailView.as_view(), name="detail"),
    path("<int:pk>/enroll/", views.enroll, name="enroll"),
    path('', views.course_list, name='course_list'),

]
