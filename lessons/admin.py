from django.contrib import admin

from .models import Lesson


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'course',
        'publish_at',
        'created_at',
    )

    search_fields = (
        'title',
    )

    list_filter = (
        'publish_at',
        'created_at',
    )
