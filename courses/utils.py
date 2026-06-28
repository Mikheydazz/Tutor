from lessons.models import Lesson, LessonProgress


def get_course_progress(course, student):

    lessons = Lesson.objects.filter(course=course)

    total = lessons.count()

    if total == 0:
        return 0

    completed = LessonProgress.objects.filter(
        student=student,
        lesson__course=course,
        is_completed=True
    ).count()

    return int((completed / total) * 100)