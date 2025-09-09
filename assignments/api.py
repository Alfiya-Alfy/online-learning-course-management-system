from rest_framework import viewsets, permissions
from .models import Assignment, Submission
from .serializers import AssignmentSerializer, SubmissionSerializer
class IsInstructorOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated and request.user.is_instructor
class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all().select_related("course")
    serializer_class = AssignmentSerializer
    permission_classes = [IsInstructorOrReadOnly]
class SubmissionViewSet(viewsets.ModelViewSet):
    serializer_class = SubmissionSerializer; permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        user = self.request.user
        if user.is_instructor:
            return Submission.objects.filter(assignment__course__instructor=user).select_related("assignment","student")
        return Submission.objects.filter(student=user).select_related("assignment","student")
    def perform_create(self, serializer):
        serializer.save(student=self.request.user)
