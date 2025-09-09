from django.shortcuts import render, get_object_or_404, redirect
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from .models import Assignment, Submission
from .forms import AssignmentForm, SubmissionForm
class InstructorRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_instructor
class AssignmentListView(generic.ListView):
    model = Assignment; template_name="assignments/assignment_list.html"; context_object_name="assignments"; paginate_by=10
class AssignmentDetailView(generic.DetailView):
    model = Assignment; template_name="assignments/assignment_detail.html"
class AssignmentCreateView(LoginRequiredMixin, InstructorRequiredMixin, generic.CreateView):
    model = Assignment; form_class = AssignmentForm; template_name="assignments/assignment_form.html"
@login_required
def submit_assignment(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    if request.method == "POST":
        form = SubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            Submission.objects.create(assignment=assignment, student=request.user, file=form.cleaned_data["file"])
            return redirect("assignments:detail", pk=pk)
    else:
        form = SubmissionForm()
    return render(request, "assignments/submit.html", {"form": form, "assignment": assignment})


def assignment_list(request):
    assignments = Assignment.objects.all()
    return render(request, 'assignments/assignment_list.html', {'assignments': assignments})
