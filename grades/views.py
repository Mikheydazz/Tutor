from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required

from lessons.models import Lesson
from users.models import User

from .models import Grade
from .forms import GradeForm


@login_required
def add_grade_view(request, lesson_id, student_id):

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id
    )

    student = get_object_or_404(
        User,
        id=student_id
    )

    if request.user != lesson.course.teacher:
        return redirect('course_list')

    grade, created = Grade.objects.get_or_create(
        lesson=lesson,
        student=student,
        defaults={'score': 0}
    )

    form = GradeForm(
        instance=grade
    )

    if request.method == 'POST':

        form = GradeForm(
            request.POST,
            instance=grade
        )

        if form.is_valid():

            form.save()

            return redirect(
                'lesson_detail',
                pk=lesson.id
            )

    return render(
        request,
        'grades/add_grade.html',
        {
            'form': form,
            'lesson': lesson,
            'student': student
        }
    )


@login_required
def my_grades_view(request):

    grades = request.user.grades.select_related(
        'lesson',
        'lesson__course'
    ).order_by('-id')

    return render(
        request,
        'grades/my_grades.html',
        {
            'grades': grades
        }
    )
