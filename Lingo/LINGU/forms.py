
from django import forms

from .models import Flashcard


class FlashcardForm(forms.ModelForm):

    class Meta:

        model = Flashcard

        fields = [
            'deck',
            'word',
            'meaning',
            'is_public'
        ]
        labels = {
            'deck': 'Zestaw',
            'word': 'Słowo',
            'meaning': 'Znaczenie',
            'is_public': 'Publiczna'
        }