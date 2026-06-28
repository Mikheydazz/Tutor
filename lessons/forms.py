from django import forms

from .models import Lesson
from ckeditor.widgets import CKEditorWidget


class LessonForm(forms.ModelForm):

    class Meta:

        model = Lesson

        fields = (
            'title',
            'image',
            'video_url',
            'content',
            'attachment',
            'publish_at',
        )

        widgets = {
            'content': CKEditorWidget(),
            'publish_at': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            )
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs['class'] = 'form-control'
