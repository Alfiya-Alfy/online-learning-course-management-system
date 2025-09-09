from rest_framework import serializers
from .models import Course, Enrollment
class CourseSerializer(serializers.ModelSerializer):
    instructor_username = serializers.ReadOnlyField(source="instructor.username")
    class Meta:
        model = Course; fields = ["id","title","description","instructor","instructor_username","created_at"]
class EnrollmentSerializer(serializers.ModelSerializer):
    student_username = serializers.ReadOnlyField(source="student.username")
    course_title = serializers.ReadOnlyField(source="course.title")
    class Meta:
        model = Enrollment; fields = ["id","student","student_username","course","course_title","enrolled_at"]
