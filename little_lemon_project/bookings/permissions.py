from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    if request.method in permissions.SAFE_METHODS:
        pass
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        if request.user and request.user.is_staff:
            return True
        return hasattr(obj, 'user') and obj.user == request.user
