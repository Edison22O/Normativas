from django.views.generic import ListView, CreateView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Group

class TeacherRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and getattr(self.request.user, 'role', '') == 'teacher'

class GroupListView(LoginRequiredMixin, ListView):
    model = Group
    template_name = 'groups/list.html'

class GroupCreateView(LoginRequiredMixin, TeacherRequiredMixin, CreateView):
    model = Group
    fields = ['name']
    template_name = 'groups/create.html'
    success_url = reverse_lazy('groups:list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


def join_group(request, pk):
    group = get_object_or_404(Group, pk=pk)
    if request.user.is_authenticated and getattr(request.user, 'role', '') == 'student':
        group.members.add(request.user)
    return redirect('groups:list')
