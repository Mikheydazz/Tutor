from django.urls import path

from . import views

urlpatterns = [

    path(
        'add/<int:lesson_id>/<int:student_id>/',
        views.add_grade_view,
        name='add_grade'
    ),

    path(
        'my/',
        views.my_grades_view,
        name='my_grades'
    ),
]
