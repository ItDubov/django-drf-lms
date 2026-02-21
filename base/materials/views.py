from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from .permissions import IsModer, IsOwner
from .models import Course, Lesson
from .serializers import CourseSerializer, LessonSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get_permissions(self):
        """
        POST      → только авторизованный НЕ модератор
        PUT/PATCH → владелец ИЛИ модератор
        DELETE    → только владелец
        GET       → любой авторизованный
        """

        if self.action == "create":  # POST
            permission_classes = [IsAuthenticated, ~IsModer]

        elif self.action in ["update", "partial_update"]:  # PUT/PATCH
            permission_classes = [IsAuthenticated, IsOwner | IsModer]

        elif self.action == "destroy":  # DELETE
            permission_classes = [IsAuthenticated, IsOwner]

        else:  # list, retrieve
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class LessonListCreateAPIView(generics.ListCreateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            permission_classes = [IsAuthenticated, ~IsModer]
        else:  # GET
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class LessonRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

    def get_permissions(self):
        if self.request.method in ["PUT", "PATCH"]:
            permission_classes = [IsAuthenticated, IsOwner | IsModer]

        elif self.request.method == "DELETE":
            permission_classes = [IsAuthenticated, IsOwner]

        else:  # GET
            permission_classes = [IsAuthenticated]

        return [permission() for permission in permission_classes]