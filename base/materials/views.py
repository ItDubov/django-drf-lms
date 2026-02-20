from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from .permissions import IsModer, IsOwner, IsOwnerOrReadOnlyForModer
from .models import Course, Lesson
from .serializers import CourseSerializer, LessonSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnlyForModer]

    def perform_create(self, serializer):
        # Владелец автоматически сохраняется при создании
        serializer.save(owner=self.request.user)

    def get_permissions(self):
        """
        Тонкая настройка прав для Course:
        - POST: только аутентифицированный пользователь (создатель)
        - PUT/PATCH/DELETE: только владелец
        - GET: владелец и модератор
        """
        if self.request.method == 'POST':
            permission_classes = [IsAuthenticated]
        elif self.request.method in ['PUT', 'PATCH', 'DELETE']:
            permission_classes = [IsAuthenticated, IsOwner]
        else:  # GET, HEAD, OPTIONS
            permission_classes = [IsAuthenticated, IsOwnerOrReadOnlyForModer]
        return [perm() for perm in permission_classes]


class LessonListCreateAPIView(generics.ListCreateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnlyForModer]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_permissions(self):
        if self.request.method == 'POST':
            permission_classes = [IsAuthenticated]
        else:  # GET
            permission_classes = [IsAuthenticated, IsOwnerOrReadOnlyForModer]
        return [perm() for perm in permission_classes]


class LessonRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnlyForModer]

    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            permission_classes = [IsAuthenticated, IsOwner]
        else:  # GET
            permission_classes = [IsAuthenticated, IsOwnerOrReadOnlyForModer]
        return [perm() for perm in permission_classes]