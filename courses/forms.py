from django import forms

from .models import Course
from users.models import User

class CourseForm(forms.ModelForm):

    class Meta:

        model = Course

        fields = (
            'title',
            'image',
            'description',
            'students',
        )

        widgets = {

            'description': forms.Textarea(
                attrs={
                    'rows': 5
                }
            ),

            'students': forms.SelectMultiple(
                attrs={
                    'class': 'form-select'
                }
            )
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs['class'] = 'form-control'
            


class AddStudentForm(forms.Form):

    student = forms.ModelChoiceField(
        queryset=User.objects.filter(role='student'),
        widget=forms.Select(
            attrs={
                'class': 'form-select'
            }
        )
    )

