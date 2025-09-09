from rest_framework import serializers
from .models import Assignment, Submission
class AssignmentSerializer(serializers.ModelSerializer):
    course_title = serializers.ReadOnlyField(source="course.title")
    class Meta: model = Assignment; fields = ["id","course","course_title","title","description","due_date"]
class SubmissionSerializer(serializers.ModelSerializer):
    assignment_title = serializers.ReadOnlyField(source="assignment.title")
    student_username = serializers.ReadOnlyField(source="student.username")
    class Meta: model = Submission; fields = ["id","assignment","assignment_title","student","student_username","file","submitted_at"]
