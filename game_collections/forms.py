from django import forms

from .models import GameCollection



class GameCollectionForm(forms.ModelForm):
    class Meta:
        model = GameCollection
        fields = ('name', 'description', 'games')

        labels = {
            'name': 'Collection Name',
            'description': 'Description',
            'games': 'Games',
        }

        help_texts = {
            'name': 'Enter at least 3 characters.',
            'description': 'Optional description of your collection.',
            'games': 'Select the games you want to include.',
        }


        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Wishlist',
                }
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Describe your collection',
                }
            ),
            'games': forms.CheckboxSelectMultiple(),
        }


    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if len(name) < 3:
            raise forms.ValidationError(
                'Collection name must contain at least 3 characters.'
            )


        if self.user is not None:
            collections = GameCollection.objects.filter(
                user=self.user,
                name__iexact=name,
            )

            if self.instance.pk:
                collections = collections.exclude(
                    pk=self.instance.pk
                )

            if collections.exists():
                raise forms.ValidationError(
                    'You already have a collection with this name.'
                )


        return name
