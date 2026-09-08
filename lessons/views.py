from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.utils import timezone

from courses.models import Course
from .models import Lesson, LessonProgress, HomeworkSubmission, HomeworkFile
from .forms import LessonForm, HomeworkSubmissionForm


@login_required
def create_lesson_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    if request.user != course.teacher:
        return redirect('course_list')
    
    form = LessonForm()
    
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES)
        
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            
            # Если publish_at не указан, устанавливаем текущее время
            if not lesson.publish_at:
                lesson.publish_at = timezone.now()
            
            lesson.save()
            
            return redirect('course_detail', pk=course.id)
    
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

    submission = None
    submission_form = None

    # Проверяем: пользователь либо учитель, либо студент
    is_teacher = (request.user == lesson.course.teacher)
    is_student = lesson.course.students.filter(
        id=request.user.id
    ).exists()

    if not (is_teacher or is_student):
        return redirect('course_list')

    if request.user.is_student():

        submission = HomeworkSubmission.objects.filter(
            lesson=lesson,
            student=request.user
        ).first()

        if lesson.accept_homework:

            submission_form = HomeworkSubmissionForm()

            if request.method == "POST":

                submission_form = HomeworkSubmissionForm(
                    request.POST
                )

                files = request.FILES.getlist('files')

                if submission_form.is_valid() and files:

                    hw, created = HomeworkSubmission.objects.get_or_create(
                        lesson=lesson,
                        student=request.user
                    )

                    hw.comment = submission_form.cleaned_data['comment']
                    hw.save()

                    for uploaded_file in files:

                        HomeworkFile.objects.create(
                            submission=hw,
                            file=uploaded_file
                        )

                    return redirect(
                        'lesson_detail',
                        pk=lesson.id
                    )

    if not lesson.is_published():

        if request.user != lesson.course.teacher:
            return redirect('course_list')

    return render(
        request,
        'lessons/lesson_detail.html',
        {
            'lesson': lesson,
            'is_completed': is_completed,
            'submission': submission,
            'submission_form': submission_form,
        }
    )


@login_required
def schedule_view(request):

    upcoming_lessons = Lesson.objects.filter(
        publish_at__gt=timezone.now()
    ).order_by('publish_at')
    
    user_courses = request.user.courses.all()  # Курсы, на которые подписан пользователь
    upcoming_lessons = upcoming_lessons.filter(
        course__in=user_courses
    )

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

