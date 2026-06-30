from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required

from courses.models import Course

from .models import Message
from .forms import MessageForm


@login_required
def course_chat_view(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    if request.user != course.teacher and \
       request.user not in course.students.all():

        return redirect('dashboard')

    messages = course.messages.select_related(
        'sender'
    )

    form = MessageForm()

    if request.method == 'POST':

        form = MessageForm(request.POST)

        if form.is_valid():

            message = form.save(
                commit=False
            )

            message.sender = request.user
            message.course = course

            message.save()

            return redirect(
                'course_chat',
                course_id=course.id
            )

    return render(
        request,
        'chat/course_chat.html',
        {
            'course': course,
            'messages': messages,
            'form': form
        }
    )
