from django.contrib import admin
from .models import Deck, Flashcard, Review


@admin.register(Deck)
class DeckAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name'
    )


@admin.register(Flashcard)
class FlashcardAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'word',
        'meaning',
        'deck',
        'user',
        'is_public'
    )

    search_fields = (
        'word',
        'meaning'
    )

    list_filter = (
        'is_public',
        'deck'
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'flashcard',
        'is_correct',
        'created_at'
    )

    list_filter = (
        'is_correct',
        'created_at'
    )

    search_fields = (
        'user__username',
        'flashcard__word'
    )