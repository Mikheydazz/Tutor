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

]
