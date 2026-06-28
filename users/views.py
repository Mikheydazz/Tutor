from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from courses.utils import get_course_progress

from courses.models import Course
from lessons.models import Lesson
from grades.models import Grade

from .forms import RegisterForm


def home_view(request):

    return render(
        request,
        'users/home.html'
    )

@login_required
def dashboard_view(request):

    user = request.user

    context = {}

    # ===== TEACHER =====
    if user.is_teacher():

        courses = Course.objects.filter(teacher=user)

        lessons = Lesson.objects.filter(
            course__teacher=user
        ).order_by('-created_at')[:5]

        students_count = sum(course.students.count() for course in courses)

        context = {
            "courses": courses,
            "lessons": lessons,
            "students_count": students_count,
            "role": "teacher"
        }

    # ===== STUDENT =====
    else:

        courses = user.courses.all()

        grades = Grade.objects.filter(student=user).select_related('lesson').order_by('-id')[:5]

        upcoming_lessons = Lesson.objects.filter(
            course__students=user,
            publish_at__gt=timezone.now()
        ).order_by('publish_at')[:5]
        
        courses_data = []

        for course in courses:
            progress = get_course_progress(course, user)

            courses_data.append({
                "course": course,
                "progress": progress
            })

        context = {
            "courses_data": courses_data,
            "grades": grades,
            "upcoming_lessons": upcoming_lessons,
            "role": "student"
        }

    return render(request, "users/dashboard.html", context)

def register_view(request):

    if request.user.is_authenticated:
        return redirect('profile')

    form = RegisterForm()

    if request.method == 'POST':

        form = RegisterForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Аккаунт успешно создан'
            )

            return redirect('profile')

    return render(
        request,
        'users/register.html',
        {
            'form': form
        }
    )


def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        messages.error(
            request,
            'Неверный логин или пароль'
        )

    return render(
        request,
        'users/login.html'
    )


@login_required
def logout_view(request):

    logout(request)

    return redirect('login')


@login_required
def profile_view(request):

    return render(
        request,
        'users/profile.html'
    )
