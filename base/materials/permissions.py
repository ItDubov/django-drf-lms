from rest_framework import permissions

class IsModer(permissions.BasePermission):
    """
    Позволяет доступ только пользователям из группы 'moderators'.
    """
    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            request.user.groups.filter(name='moderators').exists()
        )

class IsOwner(permissions.BasePermission):
    """
    Позволяет владельцу объекта редактировать/просматривать объект.
    """
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user

class IsOwnerOrReadOnlyForModer(permissions.BasePermission):
    """
    Разрешает модератору только просмотр объектов.
    Владельцу разрешает полный доступ.
    """
    def has_object_permission(self, request, view, obj):
        # Если пользователь модератор
        if request.user.groups.filter(name='moderators').exists():
            # Модератор может только GET, HEAD, OPTIONS
            return request.method in permissions.SAFE_METHODS
        # Владельцы могут всё
        return obj.owner == request.user