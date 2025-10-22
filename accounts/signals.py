from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings

User = settings.AUTH_USER_MODEL

from django.apps import apps

@receiver(post_save)
def set_role_for_superuser(sender, instance, created, **kwargs):
    # Avoid running for non-user models
    UserModel = apps.get_model(settings.AUTH_USER_MODEL)
    if not isinstance(instance, UserModel):
        return

    if instance.is_superuser and instance.role != 'admin':
        instance.role = 'admin'
        # mark is_staff True as well
        instance.is_staff = True
        instance.save()
