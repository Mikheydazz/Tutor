from django.db import models
from django.conf import settings
from django.utils import timezone
from users.models import User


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
    

class Test(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="tests"
    )

    title = models.CharField(
        max_length=200,
        verbose_name="Название"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание"
    )

    image = models.ImageField(
        upload_to="tests/",
        blank=True,
        null=True,
        verbose_name="Изображение"
    )

    link = models.URLField(
        verbose_name="Ссылка на тест"
    )

    available_from = models.DateTimeField(
        default=timezone.now,
        verbose_name="Доступен с"
    )

    available_until = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name="Доступен до"
    )

    is_mock_exam = models.BooleanField(
        default=True,
        verbose_name="Пробный экзамен"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-available_from"]
        verbose_name = "Тест"
        verbose_name_plural = "Тесты"

    def __str__(self):
        return self.title

    @property
    def is_available(self):
        now = timezone.now()

        if now < self.available_from:
            return False

        if self.available_until and now > self.available_until:
            return False

        return True
    

class TestResult(models.Model):
    test = models.ForeignKey(
        Test,
        on_delete=models.CASCADE,
        related_name="results"
    )

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    completed = models.BooleanField(
        default=False,
        verbose_name="Пройден"
    )

    score = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Результат"
    )

    teacher_comment = models.TextField(
        blank=True,
        verbose_name="Комментарий преподавателя"
    )

    completed_at = models.DateTimeField(
        blank=True,
        null=True
    )

    class Meta:
        unique_together = ("test", "student")
        verbose_name = "Результат теста"
        verbose_name_plural = "Результаты тестов"

    def __str__(self):
        return f"{self.student} — {self.test}"
    

class TestSubmission(models.Model):
    test = models.ForeignKey(
        Test,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    completed = models.BooleanField(default=False)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    score = models.CharField(
        max_length=20,
        blank=True
    )

    class Meta:
        unique_together = ("test", "student")

    def __str__(self):
        return f"{self.student} - {self.test}"


class CourseFile(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='files'
    )

    title = models.CharField(
        max_length=255,
        verbose_name='Название файла'
    )

    file = models.FileField(
        upload_to='course_files/',
        verbose_name='Файл'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'Файл курса'
        verbose_name_plural = 'Файлы курса'

    def __str__(self):
        return self.title