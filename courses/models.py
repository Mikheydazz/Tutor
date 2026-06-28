from django.db import models
from django.conf import settings


class Course(models.Model):

    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='created_courses'
    )

    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='courses',
        blank=True
    )

    title = models.CharField(
        max_length=255
    )

    image = models.ImageField(
        upload_to='courses/'
    )

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title
