from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from apps.users.models import User

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):
        # Standard JWT validation
        data = super().validate(attrs)
        user = self.user

        # Permissions: role + user
        role_perms = user.role.rolepermission_set.values_list('permission__name', flat=True) if user.role else []
        user_perms = user.userpermission_set.values_list('permission__name', flat=True)
        all_perms = list(set(list(role_perms) + list(user_perms)))

        #This adds user info
        data['user'] = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role.name if user.role else None,
            "permissions": all_perms
        }

        return data