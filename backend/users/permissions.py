from rest_framework.permissions import SAFE_METHODS, BasePermission

from users.models import User


def is_admin(user):
    return user.is_authenticated and user.role == User.Role.ADMIN


class IsAdminRoleOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        return is_admin(request.user)