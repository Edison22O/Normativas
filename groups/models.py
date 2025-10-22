from django.db import models
from django.conf import settings

class Group(models.Model):
    name = models.CharField(max_length=200)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_groups')
    # Avoid clashing with the built-in `groups` field on AbstractUser
    members = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='member_groups', blank=True)

    def __str__(self):
        return self.name
