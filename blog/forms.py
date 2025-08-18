from django import forms


class ContactUsForm(forms.Form):
    name = forms.CharField(label='Your name', max_length=100)
    email = forms.EmailField(label='Your email')
    message = forms.CharField(label='Your Message', widget=forms.Textarea)

    def save(self):
        pass
