from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.utils import timezone

from courses.models import Course
from .models import Lesson, LessonProgress
from .forms import LessonForm


@login_required
def create_lesson_view(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    if request.user != course.teacher:
        return redirect('course_list')

    form = LessonForm()

    if request.method == 'POST':

        form = LessonForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            lesson = form.save(commit=False)

            lesson.course = course

            lesson.save()

            return redirect(
                'course_detail',
                pk=course.id
            )

    return render(
        request,
        'lessons/create_lesson.html',
        {
            'form': form,
            'course': course
        }
    )


@login_required
def lesson_detail_view(request, pk):

    lesson = get_object_or_404(
        Lesson,
        pk=pk
    )

    is_completed = LessonProgress.objects.filter(
        student=request.user,
        lesson=lesson,
        is_completed=True
    ).exists()

    if not lesson.is_published():

        if request.user != lesson.course.teacher:

            return redirect('course_list')

    return render(
        request,
        'lessons/lesson_detail.html',
        {
            'lesson': lesson,
            'is_completed': is_completed,
        }
    )


@login_required
def schedule_view(request):

    upcoming_lessons = Lesson.objects.filter(
        publish_at__gt=timezone.now()
    ).order_by('publish_at')

    return render(
        request,
        'lessons/schedule.html',
        {
            'upcoming_lessons': upcoming_lessons
        }
    )
    
@login_required
def complete_lesson(request, pk):

    lesson = get_object_or_404(Lesson, pk=pk)

    progress, created = LessonProgress.objects.get_or_create(
        student=request.user,
        lesson=lesson
    )

    progress.is_completed = True
    progress.save()

    return redirect('lesson_detail', pk=lesson.id)

@login_required
def uncomplete_lesson(request, pk):

    lesson = get_object_or_404(Lesson, pk=pk)

    progress, created = LessonProgress.objects.get_or_create(
        student=request.user,
        lesson=lesson
    )

    progress.is_completed = False
    progress.save()

    return redirect('lesson_detail', pk=lesson.id)
