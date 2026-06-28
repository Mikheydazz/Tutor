from django.urls import path

from . import views

urlpatterns = [

    path(
        'create/<int:course_id>/',
        views.create_lesson_view,
        name='create_lesson'
    ),

    path(
        '<int:pk>/',
        views.lesson_detail_view,
        name='lesson_detail'
    ),

    path(
        'schedule/all/',
        views.schedule_view,
        name='schedule'
    ),
    
    path(
        'complete/<int:pk>/',
        views.complete_lesson,
        name='complete_lesson'
    ),
    
    path(
        'uncomplete/<int:pk>/',
        views.uncomplete_lesson,
        name='uncomplete_lesson'
    ),
]
