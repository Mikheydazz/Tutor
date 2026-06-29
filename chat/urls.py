from django.urls import path

from . import views

urlpatterns = [

    path(
        '<int:course_id>/',
        views.course_chat_view,
        name='course_chat'
    ),
]
