from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

class DashboardHome(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/home.html'

class TeacherDashboard(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/teacher.html'

class StudentDashboard(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/student.html'
