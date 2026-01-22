# accounts/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

class SignUpForm(UserCreationForm):
    # choose to register as staff member
    is_staff_member = forms.BooleanField(label='Register as staff member', required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def save(self, commit=True):
        user = super().save(commit=False)
        # set staff status based on the form input
        if self.cleaned_data['is_staff_member']:
            user.is_staff = True
        if commit:
            user.save()
        return user