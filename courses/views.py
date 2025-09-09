from django.shortcuts import render, get_object_or_404, redirect
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from .models import Course, Enrollment
from .forms import CourseForm
from progress.models import Progress
class CourseListView(generic.ListView):
    model = Course; template_name="courses/course_list.html"; context_object_name="courses"; paginate_by=10
class InstructorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_instructor
class CourseCreateView(LoginRequiredMixin, InstructorRequiredMixin, generic.CreateView):
    model = Course; form_class = CourseForm; template_name="courses/course_form.html"
    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)
class CourseDetailView(generic.DetailView):
    model = Course; template_name="courses/course_detail.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated and hasattr(self.request.user, "is_student") and self.request.user.is_student:
            progress = Progress.objects.filter(student=self.request.user, course=self.object).first()
            context["progress"] = progress.progress_percent if progress else 0
        return context
@login_required
def enroll(request, pk):
    course = get_object_or_404(Course, pk=pk)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    return redirect("courses:detail", pk=pk)

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})