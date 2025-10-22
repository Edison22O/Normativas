from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='landing.html'), name='landing'),
    path('info/', TemplateView.as_view(template_name='info.html'), name='info'),
    path('accounts/', include('accounts.urls')),
    path('groups/', include('groups.urls')),
    path('tasks/', include('tasks.urls')),
    path('dashboard/', include('dashboard.urls')),
]
