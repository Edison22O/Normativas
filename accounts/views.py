from django.contrib.auth import views as auth_views
from django.shortcuts import redirect
from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm
from .models import User

class LoginView(auth_views.LoginView):
    template_name = 'accounts/login.html'

    def get_success_url(self):
        user = self.request.user
        # Prioritize explicit admin/staff flags
        if getattr(user, 'is_superuser', False) or getattr(user, 'is_staff', False) or getattr(user, 'role', '') in ('admin', 'teacher'):
            return '/dashboard/teacher/'

        # Default student/usuario
        if getattr(user, 'role', '') in ('usuario', 'student'):
            return '/dashboard/student/'

        return '/dashboard/'

class LogoutView(auth_views.LogoutView):
    next_page = '/'


class StudentRegisterView(CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:login')

    def form_valid(self, form):
        # set role to usuario
        form.instance.role = 'usuario'
        return super().form_valid(form)


class TeacherRegisterView(CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:login')

    def form_valid(self, form):
        # teachers get role 'teacher' and staff flag so they can access teacher pages
        form.instance.role = 'teacher'
        form.instance.is_staff = True
        return super().form_valid(form)
