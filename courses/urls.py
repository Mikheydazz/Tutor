from django.urls import path

from . import views

urlpatterns = [

    path(
        '',
        views.course_list_view,
        name='course_list'
    ),

    path(
        'create/',
        views.create_course_view,
        name='create_course'
    ),

    path(
        '<int:pk>/',
        views.course_detail_view,
        name='course_detail'
    ),
    
    path(
        '<int:pk>/students/',
        views.manage_students_view,
        name='manage_students'
    ),

    path(
        '<int:course_id>/students/remove/<int:student_id>/',
        views.remove_student_view,
        name='remove_student'
    ),
    
    path(
        "<int:course_id>/tests/",
        views.course_tests,
        name="course_tests",
    ),

    path(
        "<int:course_id>/tests/create/",
        views.test_create,
        name="test_create",
    ),

    path(
        "tests/<int:pk>/edit/",
        views.test_edit,
        name="test_edit",
    ),

    path(
        "tests/<int:pk>/delete/",
        views.test_delete,
        name="test_delete",
    ),
    
    path(
        "<int:course_id>/student-tests/",
        views.student_tests,
        name="student_tests",
    ),

    path(
        "tests/<int:pk>/complete/",
        views.complete_test,
        name="complete_test",
    ),
    
    path(
        "<int:course_id>/test-results/",
        views.test_results,
        name="test_results",
    ),

    path(
        "submission/<int:pk>/score/",
        views.edit_test_score,
        name="edit_test_score",
    ),
    
    path(
        "my-test-results/",
        views.my_test_results,
        name="my_test_results",
    ),
    
    path(
        '<int:course_id>/files/',
        views.course_files,
        name='course_files'
    ),

    path(
        '<int:course_id>/files/upload/',
        views.course_file_upload,
        name='course_file_upload'
    ),

    path(
        'course-file/<int:pk>/delete/',
        views.course_file_delete,
        name='course_file_delete'
    ),

]
