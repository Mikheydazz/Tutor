from django import forms

from .models import Lesson, HomeworkSubmission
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
            'accept_homework',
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
        
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                # Для чекбоксов используем класс 'form-check-input'
                field.widget.attrs['class'] = 'form-check-input'
            else:
                # Для всех остальных полей - 'form-control'
                field.widget.attrs['class'] = 'form-control'
            
            
class HomeworkSubmissionForm(forms.ModelForm):

    class Meta:

        model = HomeworkSubmission

        fields = (
            'file',
            'comment'
        )

        widgets = {

            'comment': forms.Textarea(
                attrs={
                    'rows':3
                }
            )

        }

    def __init__(self,*args,**kwargs):

        super().__init__(*args,**kwargs)

        for field in self.fields.values():

            field.widget.attrs.update(
                {
                    'class':'form-control'
                }
            )
