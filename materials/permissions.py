from rest_framework import permissions


class IsModer(permissions.BasePermission):
    """
    Разрешает доступ только пользователям,
    входящим в группу 'moderators'.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name="moderators").exists()
        )


class IsOwner(permissions.BasePermission):
    """
    Разрешает доступ только владельцу объекта.
    Работает для PUT / PATCH / DELETE.
    """

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user
