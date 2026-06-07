from django.db import models
from django.contrib.auth.models import User


class Deck(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
class Flashcard(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    deck = models.ForeignKey(
        Deck,
        on_delete=models.CASCADE,
        related_name='cards'
    )

    word = models.CharField(max_length=100)

    meaning = models.CharField(max_length=255)

    is_public = models.BooleanField(default=True)

    def __str__(self):
        return self.word