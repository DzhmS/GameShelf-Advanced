from django import forms

from .models import Game, Genre

from datetime import date


class GameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = ('title', 'description', 'release_date', 'developer', 'publisher', 'genres', 'platforms', 'image')

        widgets = {
            'title': forms.TextInput(
                attrs={'placeholder': 'Enter title'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 4, 'placeholder': 'Enter description'}
            ),
            'release_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'developer': forms.TextInput(
                attrs={'placeholder': 'Enter developer'}
            ),
            'publisher': forms.TextInput(
                attrs={'placeholder': 'Enter publisher'}
            ),
            'genres': forms.CheckboxSelectMultiple(),
            'platforms': forms.CheckboxSelectMultiple(),
            'image' : forms.FileInput(),
        }

        labels = {
            'title': 'Game Title',
            'release_date': 'Release Date',
            'genres': 'Genres',
            'platforms': 'Platforms',
            'image': 'Cover Image',
        }

        help_texts = {
            'title': 'Enter at least 2 characters.',
            'release_date': 'Select the official release date.',
            'genres': 'Select one or more genres.',
            'platforms': 'Select the supported platforms.',
            'image': 'Optional cover image for the game.',
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()

        if len(title) < 2:
            raise forms.ValidationError(
                'Game title must contain at least 2 characters.'
            )

        return title


    def clean_release_date(self):
        release_date = self.cleaned_data['release_date']

        if release_date < date(1970, 1, 1):
            raise forms.ValidationError(
                'Release date cannot be earlier than January 1, 1970.'
            )

        return release_date


class GenreForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = ('name', 'description')


        widgets = {
            'name': forms.TextInput(
                attrs={'placeholder': 'Enter name'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 4, 'placeholder': 'Enter description'}
            ),
        }

        labels = {
            'name': 'Genre Name',
            'description': 'Description',
        }

        help_texts = {
            'name': 'Enter at least 2 characters.',
            'description': 'Optional description of the genre.',
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                'Genre name must contain at least 2 characters.'
            )

        return name