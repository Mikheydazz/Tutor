from django import forms

from .models import Message


class MessageForm(forms.ModelForm):

    class Meta:

        model = Message

        fields = ('content',)

        widgets = {

            'content': forms.Textarea(
                attrs={
                    'rows': 2,
                    'placeholder': 'Введите сообщение...'
                }
            )
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs['class'] = 'form-control'
