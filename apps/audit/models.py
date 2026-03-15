from django.db import models
from apps.users.models import User

class AuditLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='audit_actions')
    action = models.CharField(max_length=50)
    target_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,related_name='audit_targets')
    permission = models.CharField(max_length=100, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} {self.action} {self.permission} on {self.target_user}"