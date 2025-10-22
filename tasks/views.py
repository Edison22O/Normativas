from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Task

class TeacherRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and getattr(self.request.user, 'role', '') == 'teacher'

class TaskCreateView(LoginRequiredMixin, TeacherRequiredMixin, CreateView):
    model = Task
    fields = ['title', 'description', 'group']
    template_name = 'tasks/create.html'
    success_url = reverse_lazy('tasks:create')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)
