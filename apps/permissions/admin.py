from django.contrib import admin
from .models import Role, Permission, RolePermission, UserPermission

admin.site.register(Role)
admin.site.register(Permission)
admin.site.register(RolePermission)
admin.site.register(UserPermission)