from django.urls import path
from .views import (PaymentListAPIView,
                    UserRegisterAPIView,
                    UserListAPIView,
                    UserRetrieveUpdateDestroyAPIView)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('payments/', PaymentListAPIView.as_view(),
         name='payment-list'),
    path('token/', TokenObtainPairView.as_view(),
         name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(),
         name='token_refresh'),

    # Пользователи
    path('register/', UserRegisterAPIView.as_view(),
         name='user-register'),
    path('', UserListAPIView.as_view(), name='user-list'),
    path('<int:pk>/', UserRetrieveUpdateDestroyAPIView.as_view(),
         name='user-detail'),
]
