from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Course
from users.models import User
from .forms import CourseForm, AddStudentForm


@login_required
def course_list_view(request):

    if request.user.is_teacher():

        courses = Course.objects.filter(
            teacher=request.user
        )

    else:

        courses = request.user.courses.all()

    return render(
        request,
        'courses/course_list.html',
        {
            'courses': courses
        }
    )


@login_required
def create_course_view(request):

    if not request.user.is_teacher():
        return redirect('course_list')

    form = CourseForm()

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            course = form.save(commit=False)

            course.teacher = request.user

            course.save()

            form.save_m2m()

            return redirect('course_list')

    return render(
        request,
        'courses/create_course.html',
        {
            'form': form
        }
    )


@login_required
def course_detail_view(request, pk):
    course = get_object_or_404(Course, pk=pk)
    
    # Проверяем: пользователь либо учитель, либо студент
    is_teacher = (request.user == course.teacher)
    is_student = course.students.filter(id=request.user.id).exists()
    
    if not (is_teacher or is_student):
        return redirect('course_list')
    
    # Сортируем уроки
    lessons = course.lessons.all().order_by('-publish_at', '-created_at')
    
    return render(
        request,
        'courses/course_detail.html',
        {
            'course': course,
            'lessons': lessons,
        }
    )

@login_required
def manage_students_view(request, pk):

    course = get_object_or_404(
        Course,
        pk=pk
    )

    if request.user != course.teacher:
        return redirect('course_list')

    form = AddStudentForm()

    if request.method == 'POST':

        form = AddStudentForm(request.POST)

        if form.is_valid():

            student = form.cleaned_data['student']

            course.students.add(student)

            return redirect(
                'manage_students',
                pk=course.id
            )

    return render(
        request,
        'courses/manage_students.html',
        {
            'course': course,
            'form': form
        }
    )


@login_required
def remove_student_view(request, course_id, student_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    if request.user != course.teacher:
        return redirect('course_list')

    student = get_object_or_404(
        User,
        id=student_id
    )

    course.students.remove(student)

    return redirect(
        'manage_students',
        pk=course.id
    )
