from django import forms

from .models import Comment, ContactMessage


class ContactUsForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ("name", "email", "message")
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name", "class": "form-control"}),
            "email": forms.EmailInput(attrs={"placeholder": "Your email", "class": "form-control"}),
            "message": forms.Textarea(
                attrs={"placeholder": "Your message", "rows": 5, "class": "form-control"}
            ),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("body",)
        widgets = {
            "body": forms.Textarea(
                attrs={
                    "rows": 6,
                    "id": "body",
                    "placeholder": "Type your comment",
                    "required": True,
                }
            )
        }
