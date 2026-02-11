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


class IsOwnerOrModer(permissions.BasePermission):
    """
    Позволяет владельцу объекта или модератору редактировать/просматривать объект.
    """

    def has_object_permission(self, request, view, obj):
        # Модератор может делать что угодно, кроме создания и удаления (логика контроллера)
        if request.user.groups.filter(name='moderators').exists():
            return True
        # Остальные пользователи могут работать только со своими объектами
        return obj.owner == request.user
