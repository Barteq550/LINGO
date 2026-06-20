from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone

from .models import Deck, Flashcard, Review


class DeckModelTest(TestCase):

    def test_create_deck(self):

        deck = Deck.objects.create(
            name='Angielski A1'
        )

        self.assertEqual(
            deck.name,
            'Angielski A1'
        )


class FlashcardModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='123456'
        )

        self.deck = Deck.objects.create(
            name='Angielski A1'
        )

    def test_create_flashcard(self):

        card = Flashcard.objects.create(
            user=self.user,
            deck=self.deck,
            word='computer',
            meaning='komputer'
        )

        self.assertEqual(
            card.word,
            'computer'
        )

        self.assertEqual(
            card.meaning,
            'komputer'
        )

    def test_default_values(self):

        card = Flashcard.objects.create(
            user=self.user,
            word='dog',
            meaning='pies'
        )

        self.assertEqual(card.interval, 1)
        self.assertEqual(card.repetitions, 0)
        self.assertEqual(card.ease_factor, 2.5)
        self.assertEqual(card.status, 'new')


class ReviewModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='123456'
        )

        self.card = Flashcard.objects.create(
            user=self.user,
            word='cat',
            meaning='kot'
        )

    def test_create_review(self):

        review = Review.objects.create(
            user=self.user,
            flashcard=self.card,
            is_correct=True
        )

        self.assertTrue(
            review.is_correct
        )

        self.assertEqual(
            review.flashcard.word,
            'cat'
        )


class StudyViewTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='123456'
        )

        self.client.login(
            username='testuser',
            password='123456'
        )

        self.card = Flashcard.objects.create(
            user=self.user,
            word='computer',
            meaning='komputer',
            is_public=False,
            next_review=timezone.now()
        )

    def test_study_page_loads(self):

        response = self.client.get(
            '/study/?own=1'
        )

        self.assertEqual(
            response.status_code,
            200
        )

    def test_correct_answer(self):

        response = self.client.post(
            '/study/?own=1',
            {
                'card_id': self.card.id,
                'answer': 'komputer'
            }
        )

        self.assertEqual(
            response.status_code,
            200
        )

    def test_wrong_answer(self):

        response = self.client.post(
            '/study/?own=1',
            {
                'card_id': self.card.id,
                'answer': 'pies'
            }
        )

        self.assertEqual(
            response.status_code,
            200
        )


class StatsViewTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='123456'
        )

        self.client.login(
            username='testuser',
            password='123456'
        )

    def test_stats_page_loads(self):

        response = self.client.get(
            '/stats/'
        )

        self.assertEqual(
            response.status_code,
            200
        )