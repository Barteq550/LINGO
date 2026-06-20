from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Deck(models.Model):

    name = models.CharField(
        max_length=255
    )

    def __str__(self):

        return self.name


class Flashcard(models.Model):


    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    deck = models.ForeignKey(
        Deck,
        on_delete=models.CASCADE,
        related_name='cards',
        null=True,
        blank=True
    )

    word = models.CharField(
        max_length=100
    )

    meaning = models.CharField(
        max_length=255
    )

    is_public = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        default=timezone.now
    )

    # =========================
    # SPACED REPETITION
    # =========================

    # kiedy pokazać ponownie
    next_review = models.DateTimeField(
        default=timezone.now
    )

    # odstęp czasowy
    interval = models.IntegerField(
        default=1
    )

    # liczba poprawnych powtórek
    repetitions = models.IntegerField(
        default=0
    )

    # łatwość fiszki
    ease_factor = models.FloatField(
        default=2.5
    )

    # ostatnia powtórka
    last_review = models.DateTimeField(
        null=True,
        blank=True
    )

    # ile razy źle pod rząd
    wrong_streak = models.IntegerField(
        default=0
    )

    # status nauki
    STATUS_CHOICES = [

        ('new', 'New'),
        ('learning', 'Learning'),
        ('review', 'Review'),
        ('mastered', 'Mastered')

    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )

    def __str__(self):

        return self.word
    
class Review(models.Model):


    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    flashcard = models.ForeignKey(
        Flashcard,
        on_delete=models.CASCADE
    )

    is_correct = models.BooleanField()

    created_at = models.DateTimeField(
        default=timezone.now
    )
class UserStats(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    # całkowity czas nauki w sekundach
    total_study_time = models.IntegerField(
        default=0
    )

    # aktualna sesja
    session_start = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):

        return self.user.username