from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required

from courses.models import Course

from .models import Post
from .forms import PostForm


@login_required
def create_post_view(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    if request.user != course.teacher:
        return redirect('course_detail', pk=course.id)

    form = PostForm()

    if request.method == 'POST':

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False)

            post.course = course

            post.save()

            return redirect(
                'course_detail',
                pk=course.id
            )

    return render(
        request,
        'posts/create_post.html',
        {
            'form': form,
            'course': course
        }
    )
