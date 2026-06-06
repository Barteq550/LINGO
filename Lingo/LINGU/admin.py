from django.contrib import admin
from .models import Deck, Flashcard

admin.site.register(Flashcard)
admin.site.register(Deck)