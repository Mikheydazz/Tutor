from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class RegisterForm(UserCreationForm):

    class Meta:

        model = User

        fields = (
            'username',
            'email',
            'role',
            'avatar',
            'meeting_link',
            'bio',
            'password1',
            'password2',
        )

        widgets = {

            'bio': forms.Textarea(
                attrs={
                    'rows': 4
                }
            )
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():

            field.widget.attrs['class'] = 'form-control'
