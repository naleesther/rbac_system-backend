from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Avoiding clashes with Django auth
    groups = models.ManyToManyField('auth.Group', related_name='custom_user_groups', blank=True)
    user_permissions = models.ManyToManyField('auth.Permission', related_name='custom_user_permissions', blank=True)

    # Optional manager relationship
    manager = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='agents')

    def __str__(self):
        return self.username