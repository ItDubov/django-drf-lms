from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from rest_framework import status
from .models import Course, Lesson, Subscription

User = get_user_model()


class LessonCRUDTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='user@test.com',
            password='1234'
        )

        self.moder = User.objects.create_user(
            email='moder@test.com',
            password='1234'
        )
        self.moder.groups.create(name='moderators')

        self.course = Course.objects.create(
            title="Test course",
            owner=self.user
        )

        self.lesson = Lesson.objects.create(
            title="Test lesson",
            course=self.course,
            owner=self.user
        )

    def test_create_lesson(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post('/materials/lessons/', {
            "title": "New lesson",
            "course": self.course.id
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_delete_lesson_not_owner(self):
        self.client.force_authenticate(user=self.moder)

        response = self.client.delete(
            f'/materials/lessons/{self.lesson.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class SubscriptionTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email='user@test.com',
            password='1234'
        )

        self.course = Course.objects.create(
            title="Test course",
            owner=self.user
        )

    def test_subscribe(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post('/materials/subscription/', {
            "course_id": self.course.id
        })

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(
            Subscription.objects.filter(
                user=self.user,
                course=self.course
            ).exists()
        )

    def test_unsubscribe(self):
        Subscription.objects.create(
            user=self.user,
            course=self.course
        )

        self.client.force_authenticate(user=self.user)

        response = self.client.post('/materials/subscription/', {
            "course_id": self.course.id
        })

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(
            Subscription.objects.filter(
                user=self.user,
                course=self.course
            ).exists()
        )
