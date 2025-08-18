from django import forms
from django.contrib.auth.models import User


class EditUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'input100'}),
            'last_name': forms.TextInput(attrs={'class': 'input100'}),
            'email': forms.TextInput(attrs={'class': 'input100'})
        }
