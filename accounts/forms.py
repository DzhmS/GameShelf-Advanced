from django.contrib.auth.forms import UserCreationForm

from .models import AppUser
from django import forms

from django.utils import timezone

class AppUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label='Email address',
        help_text='Enter a valid email address.',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        }),

        error_messages={
            'required': 'Email address is required.',
            'invalid': 'Enter a valid email address.'
        }
    )


    class Meta(UserCreationForm.Meta):
        model = AppUser
        fields = ('username', 'email', 'first_name', 'last_name')

        labels = {
            'username': 'Username',
            'first_name': 'First name',
            'last_name': 'Last name',
        }

        help_texts = {
            'username': '3–24 characters. Letters, numbers, underscores and dots only.',
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a username'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your first name'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your last name'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your password',
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password',
        })

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if AppUser.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'A user with this email address already exists.'
            )

        return email



class AppUserProfileForm(forms.ModelForm):
    date_joined = forms.CharField(
        label='Member Since',
        required=False,
        disabled=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
        })
    )

    class Meta:
        model = AppUser
        fields = (
            'first_name',
            'last_name',
            'bio',
            'profile_picture',
        )

        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'bio': 'About Me',
            'profile_picture': 'Profile Picture',
        }

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your first name',
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your last name',
            }),

            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tell us about yourself...',
            }),
            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),

        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            joined_date = timezone.localtime(
                self.instance.date_joined
            )

            self.fields['date_joined'].initial = joined_date.strftime(
                '%d %B %Y'
            )
