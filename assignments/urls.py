from django.urls import path
from . import views
app_name = "assignments"
urlpatterns = [
    path("", views.AssignmentListView.as_view(), name="list"),
    path("create/", views.AssignmentCreateView.as_view(), name="create"),
    path("<int:pk>/", views.AssignmentDetailView.as_view(), name="detail"),
    path("<int:pk>/submit/", views.submit_assignment, name="submit"),
    path('', views.assignment_list, name='assignment_list'),
]
