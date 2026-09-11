from django import forms

from .models import Course
from users.models import User
from .models import Test, CourseFile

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


class TestForm(forms.ModelForm):
    class Meta:
        model = Test
        fields = [
            "title",
            "description",
            "image",
            "link",
            "available_from",
            "available_until",
            "is_mock_exam",
        ]

        widgets = {
            "available_from": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M"
            ),
            "available_until": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M"
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

        self.fields["is_mock_exam"].widget.attrs["class"] = "form-check-input"

        if self.instance.pk:
            if self.instance.available_from:
                self.initial["available_from"] = self.instance.available_from.strftime("%Y-%m-%dT%H:%M")

            if self.instance.available_until:
                self.initial["available_until"] = self.instance.available_until.strftime("%Y-%m-%dT%H:%M")
                
class CourseFileForm(forms.ModelForm):

    class Meta:
        model = CourseFile
        fields = ('title', 'file')

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Например: Материалы к уроку 1'
                }
            ),
            'file': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control'
                }
            )
        }