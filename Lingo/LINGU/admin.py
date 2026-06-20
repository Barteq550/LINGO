from django.contrib import admin
from .models import Deck, Flashcard, Review

admin.site.register(Flashcard)
admin.site.register(Deck)
admin.site.register(Review)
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