from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Course, Enrollment
from .serializers import CourseSerializer, EnrollmentSerializer
class IsInstructorOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated and request.user.is_instructor
class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().select_related("instructor")
    serializer_class = CourseSerializer
    permission_classes = [IsInstructorOrReadOnly]
    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)
    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def enroll(self, request, pk=None):
        course = self.get_object(); Enrollment.objects.get_or_create(student=request.user, course=course)
        return Response({"status":"enrolled","course":course.title})
class EnrollmentViewSet(viewsets.ModelViewSet):
    serializer_class = EnrollmentSerializer; permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        user = self.request.user
        if user.is_instructor:
            return Enrollment.objects.filter(course__instructor=user).select_related("course","student")
        return Enrollment.objects.filter(student=user).select_related("course","student")
