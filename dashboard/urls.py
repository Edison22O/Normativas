from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.DashboardHome.as_view(), name='home'),
    path('teacher/', views.TeacherDashboard.as_view(), name='teacher'),
    path('student/', views.StudentDashboard.as_view(), name='student'),
]
