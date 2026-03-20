from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import get_user_model

from .models import Payment
from .serializers import (
    PaymentSerializer,
    UserSerializer,
    UserRegisterSerializer
)
from materials.permissions import IsOwner, IsModer


User = get_user_model()


class PaymentListAPIView(generics.ListAPIView):
    """
    Модератор видит все платежи.
    Обычный пользователь — только свои.
    """
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['course', 'lesson', 'payment_method']
    ordering_fields = ['date']

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='moderators').exists():
            return Payment.objects.all()
        return Payment.objects.filter(user=user)


class UserRegisterAPIView(generics.CreateAPIView):
    """
    Регистрация доступна всем.
    """
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny]


class UserListAPIView(generics.ListAPIView):
    """
    Просмотр списка пользователей — только для авторизованных.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]


class UserRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET → любой авторизованный
    PUT/PATCH → владелец или модератор
    DELETE → только владелец
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):

        if self.request.method in ['PUT', 'PATCH']:
            permission_classes = [IsAuthenticated, IsOwner | IsModer]

        elif self.request.method == 'DELETE':
            permission_classes = [IsAuthenticated, IsOwner]

        else:  # GET
            permission_classes = [IsAuthenticated]

        return [perm() for perm in permission_classes]
