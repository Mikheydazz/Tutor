from django import forms

from .models import Grade


class GradeForm(forms.ModelForm):

    class Meta:

        model = Grade

        fields = (
            'score',
            'comment',
        )

        widgets = {

            'comment': forms.Textarea(
                attrs={
                    'rows': 4
                }
            )
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs['class'] = 'form-control'

