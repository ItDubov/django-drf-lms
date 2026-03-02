from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from django.shortcuts import get_object_or_404

from .permissions import IsModer, IsOwner
from .models import Course, Lesson, Subscription
from .serializers import CourseSerializer, LessonSerializer
from .paginators import CoursePagination, LessonPagination, MaterialsPagination


# =======================
# COURSES
# =======================

class CourseViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    pagination_class = CoursePagination
    pagination_class = MaterialsPagination

    def get_queryset(self):
        queryset = Course.objects.select_related("owner").prefetch_related(
            "lessons",
            "subscriptions"
        )

        user = self.request.user

        if user.groups.filter(name="moderators").exists():
            return queryset

        return queryset.filter(owner=user)

    def get_permissions(self):

        if self.action == "create":
            permission_classes = [IsAuthenticated, ~IsModer]

        elif self.action in ["update", "partial_update"]:
            permission_classes = [IsAuthenticated, IsOwner | IsModer]

        elif self.action == "destroy":
            permission_classes = [IsAuthenticated, IsOwner]

        else:
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


# =======================
# LESSONS
# =======================

class LessonListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = LessonSerializer
    pagination_class = LessonPagination
    pagination_class = MaterialsPagination


    def get_queryset(self):
        queryset = Lesson.objects.select_related("owner", "course")

        user = self.request.user

        if user.groups.filter(name="moderators").exists():
            return queryset

        return queryset.filter(owner=user)

    def get_permissions(self):
        if self.request.method == "POST":
            permission_classes = [IsAuthenticated, ~IsModer]
        else:
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class LessonRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = LessonSerializer

    def get_queryset(self):
        return Lesson.objects.select_related("owner", "course")

    def get_permissions(self):

        if self.request.method in ["PUT", "PATCH"]:
            permission_classes = [IsAuthenticated, IsOwner | IsModer]

        elif self.request.method == "DELETE":
            permission_classes = [IsAuthenticated, IsOwner]

        else:
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]


# =======================
# SUBSCRIPTION
# =======================

class SubscriptionAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        user = request.user
        course_id = request.data.get("course_id")

        course_item = get_object_or_404(Course, id=course_id)

        subs_item = Subscription.objects.filter(
            user=user,
            course=course_item
        )

        if subs_item.exists():
            subs_item.delete()
            message = "подписка удалена"
        else:
            Subscription.objects.create(
                user=user,
                course=course_item
            )
            message = "подписка добавлена"

        return Response({"message": message})