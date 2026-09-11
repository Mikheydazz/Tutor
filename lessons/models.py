from django.db import models
from django.utils import timezone
from django.conf import settings

from courses.models import Course
from .utils import get_video_embed
from ckeditor.fields import RichTextField


class Lesson(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons'
    )

    title = models.CharField(
        max_length=255
    )

    image = models.ImageField(
        upload_to='lessons/'
    )

    video_url = models.URLField(
        blank=True,
        null=True
    )
    
    def get_embed_url(self):
        if not self.video_url:
            return None

        return get_video_embed(self.video_url)

    content = RichTextField()

    attachment = models.FileField(
        upload_to='lesson_files/',
        blank=True,
        null=True
    )
    
    accept_homework = models.BooleanField(
        default=False,
        verbose_name='Принимать файлы от учеников'
    )

    publish_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def is_published(self):

        if self.publish_at is None:
            return True

        return self.publish_at <= timezone.now()
    
    def save(self, *args, **kwargs):
        # Если publish_at не указан, устанавливаем текущее время
        if not self.publish_at:
            self.publish_at = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-publish_at', '-created_at']
    

class LessonProgress(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='lesson_progress'
    )

    lesson = models.ForeignKey(
        'Lesson',
        on_delete=models.CASCADE,
        related_name='progress'
    )

    is_completed = models.BooleanField(default=False)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('student', 'lesson')

    def __str__(self):
        return f"{self.student} - {self.lesson}"
    
    
class HomeworkSubmission(models.Model):

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    # Оставляем для совместимости со старыми работами
    file = models.FileField(
        upload_to='homeworks/',
        blank=True,
        null=True
    )

    comment = models.TextField(
        blank=True
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            'lesson',
            'student'
        )

    def __str__(self):
        return f'{self.student} - {self.lesson}'


class HomeworkFile(models.Model):

    submission = models.ForeignKey(
        HomeworkSubmission,
        on_delete=models.CASCADE,
        related_name='files'
    )

    file = models.FileField(
        upload_to='homeworks/'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.file.name
    

    
