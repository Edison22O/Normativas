from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .forms import CustomUserCreationForm, CustomUserChangeForm

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    fieldsets = UserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_superuser')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_active')
    actions = ['make_teacher', 'make_student', 'make_admin']
    # Allow choosing role when adding a new user via admin
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    @admin.action(description='Marcar como profesor (dar acceso staff)')
    def make_teacher(self, request, queryset):
        queryset.update(role='teacher', is_staff=True)

    @admin.action(description='Marcar como estudiante')
    def make_student(self, request, queryset):
        queryset.update(role='usuario', is_staff=False, is_superuser=False)

    @admin.action(description='Marcar como admin (dar acceso staff y superuser)')
    def make_admin(self, request, queryset):
        # Grant admin role; this sets is_staff and is_superuser so the user can access admin
        queryset.update(role='admin', is_staff=True, is_superuser=True)
