from django import forms
from .models import Flashcard


class FlashcardForm(forms.ModelForm):
    class Meta:
        model = Flashcard
        fields = ['word', 'meaning']
        labels = {
            'word': 'Słowo',
            'meaning': 'Znaczenie',
        }