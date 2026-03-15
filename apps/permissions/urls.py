from rest_framework.routers import DefaultRouter
from .views import PermissionViewSet, RolePermissionViewSet, UserPermissionViewSet

router = DefaultRouter()
router.register(r'permissions', PermissionViewSet)
router.register(r'role-permissions', RolePermissionViewSet)
router.register(r'user-permissions', UserPermissionViewSet)

urlpatterns = router.urls