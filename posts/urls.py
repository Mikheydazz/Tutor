from django.urls import path

from . import views

urlpatterns = [

    path(
        'create/<int:course_id>/',
        views.create_post_view,
        name='create_post'
    ),
]
