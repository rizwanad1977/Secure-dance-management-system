from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class ArtistForm(forms.ModelForm):
    """Form for admin to create a new user with a password."""

    # BUG FIX: password fields so new artists can actually log in
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Password",
        min_length=8,
        help_text="Minimum 8 characters."
    )

    class Meta:
        model = CustomUser
        fields = [
            'username',
            'email',
            'phone',
            'age',
            'specialization',
            'role',
            'emergency_contact',
        ]

    # AGE 7-70 RULE
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 7 or age > 70):
            raise forms.ValidationError("Age must be between 7 and 70.")
        return age


class ProfileEditForm(forms.ModelForm):
    """Form for a logged-in user to edit their own profile details."""

    class Meta:
        model = CustomUser
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone',
            'age',
            'specialization',
            'emergency_contact',
        ]

    # AGE 7-70 RULE
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 7 or age > 70):
            raise forms.ValidationError("Age must be between 7 and 70.")
        return age