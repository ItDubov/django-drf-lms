from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import (
    CourseViewSet,
    LessonListCreateAPIView,
    LessonRetrieveUpdateDestroyAPIView
)

router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')

urlpatterns = [
    path('lessons/', LessonListCreateAPIView.as_view()),
    path('lessons/<int:pk>/', LessonRetrieveUpdateDestroyAPIView.as_view()),
]

urlpatterns += router.urls
