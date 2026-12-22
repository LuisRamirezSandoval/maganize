from rest_framework.permissions import SAFE_METHODS, BasePermission

from users.permissions import is_admin


class CommentPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS or request.method == "POST":
            return True
        return request.method == "DELETE" and is_admin(request.user)