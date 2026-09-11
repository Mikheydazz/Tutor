from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .models import Course, Test, TestSubmission, CourseFile
from users.models import User
from .forms import CourseForm, AddStudentForm, TestForm, CourseFileForm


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

@login_required
def course_tests(request, course_id):

    course = get_object_or_404(Course, pk=course_id)

    tests = course.tests.all()

    return render(
        request,
        "courses/course_tests.html",
        {
            "course": course,
            "tests": tests,
        },
    )

@login_required
def test_create(request, course_id):

    course = get_object_or_404(Course, pk=course_id)

    if request.user != course.teacher:
        return redirect("course_detail", pk=course.id)

    form = TestForm(
        request.POST or None,
        request.FILES or None,
    )

    if form.is_valid():

        test = form.save(commit=False)
        test.course = course
        test.save()

        return redirect(
            "course_tests",
            course_id=course.id,
        )

    return render(
        request,
        "courses/test_form.html",
        {
            "form": form,
            "course": course,
            "title": "Создать тест",
        },
    )

@login_required
def test_edit(request, pk):

    test = get_object_or_404(Test, pk=pk)

    if request.user != test.course.teacher:
        return redirect("course_tests", course_id=test.course.id)

    form = TestForm(
        request.POST or None,
        request.FILES or None,
        instance=test,
    )

    if form.is_valid():

        form.save()

        return redirect(
            "course_tests",
            course_id=test.course.id,
        )

    return render(
        request,
        "courses/test_form.html",
        {
            "form": form,
            "course": test.course,
            "title": "Редактировать тест",
        },
    )

@login_required
def test_delete(request, pk):

    test = get_object_or_404(Test, pk=pk)

    if request.user == test.course.teacher:

        course_id = test.course.id

        test.delete()

        return redirect(
            "course_tests",
            course_id=course_id,
        )

    return redirect("dashboard")

@login_required
def student_tests(request, course_id):

    course = get_object_or_404(Course, pk=course_id)

    if request.user not in course.students.all():
        return redirect("dashboard")

    now = timezone.now()

    tests = course.tests.filter(
        available_from__lte=now
    ).exclude(
        available_until__lt=now
    )

    completed = {
        s.test_id: s
        for s in TestSubmission.objects.filter(
            student=request.user,
            test__course=course
        )
    }

    return render(
        request,
        "courses/student_tests.html",
        {
            "course": course,
            "tests": tests,
            "completed": completed,
        },
    )
    
@login_required
def complete_test(request, pk):

    test = get_object_or_404(Test, pk=pk)

    if request.user not in test.course.students.all():
        return redirect("dashboard")

    submission, created = TestSubmission.objects.get_or_create(
        test=test,
        student=request.user
    )

    submission.completed = True
    submission.completed_at = timezone.now()
    submission.save()

    return redirect(
        "student_tests",
        course_id=test.course.id
    )

@login_required
def test_results(request, course_id):

    course = get_object_or_404(Course, pk=course_id)

    if request.user != course.teacher:
        return redirect("dashboard")

    submissions = (
        TestSubmission.objects
        .filter(test__course=course)
        .select_related("student", "test")
        .order_by("test__title", "student__last_name")
    )

    return render(
        request,
        "courses/test_results.html",
        {
            "course": course,
            "submissions": submissions,
        },
    )

@login_required
def edit_test_score(request, pk):

    submission = get_object_or_404(TestSubmission, pk=pk)

    if request.user != submission.test.course.teacher:
        return redirect("dashboard")

    if request.method == "POST":

        submission.score = request.POST.get("score")
        submission.save()

    return redirect(
        "test_results",
        course_id=submission.test.course.id,
    )
    
@login_required
def my_test_results(request):

    results = (
        TestSubmission.objects
        .filter(student=request.user)
        .exclude(score="")
        .select_related("test", "test__course")
    )

    return render(
        request,
        "courses/my_test_results.html",
        {
            "results": results,
        },
    )
    
@login_required
def course_files(request, course_id):

    course = get_object_or_404(
        Course,
        pk=course_id
    )

    is_teacher = request.user == course.teacher
    is_student = course.students.filter(
        id=request.user.id
    ).exists()

    if not (is_teacher or is_student):
        return redirect('course_list')

    files = course.files.all()

    return render(
        request,
        'courses/course_files.html',
        {
            'course': course,
            'files': files,
        }
    )


@login_required
def course_file_upload(request, course_id):

    course = get_object_or_404(
        Course,
        pk=course_id
    )

    if request.user != course.teacher:
        return redirect(
            'course_files',
            course_id=course.id
        )

    if request.method == 'POST':

        form = CourseFileForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            course_file = form.save(commit=False)
            course_file.course = course
            course_file.save()

            return redirect(
                'course_files',
                course_id=course.id
            )

    else:
        form = CourseFileForm()

    return render(
        request,
        'courses/course_file_form.html',
        {
            'course': course,
            'form': form,
        }
    )


@login_required
def course_file_delete(request, pk):

    course_file = get_object_or_404(
        CourseFile,
        pk=pk
    )

    course = course_file.course

    if request.user != course.teacher:
        return redirect(
            'course_files',
            course_id=course.id
        )

    if request.method == 'POST':
        course_file.delete()

    return redirect(
        'course_files',
        course_id=course.id
    )