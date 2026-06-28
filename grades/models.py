from django.db import models
from django.conf import settings

from lessons.models import Lesson


class Grade(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='grades'
    )

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='grades'
    )

    score = models.IntegerField()

    comment = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        unique_together = (
            'student',
            'lesson'
        )

    def __str__(self):

        return f'{self.student} - {self.lesson}'
