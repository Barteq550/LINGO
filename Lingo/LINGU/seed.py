# -*- coding: utf-8 -*-

from LINGU.models import Deck, Flashcard
from django.contrib.auth.models import User
from LINGU.words import *

import random


LEVELS = {
    'A1': A1_WORDS,
    'A2': A2_WORDS,
    'B1': B1_WORDS,
    'B2': B2_WORDS,
    'C1': C1_WORDS,
    'C2': C2_WORDS,
}


admin = User.objects.filter(is_superuser=True).first()

if not admin:
    print("❌ Brak superusera")
    exit()


for level, words in LEVELS.items():

    try:

        deck = Deck.objects.get(
            name=f'Angielski {level}'
        )

    except Deck.DoesNotExist:

        print(f'❌ Nie znaleziono decku: Angielski {level}')
        continue


    # usuń stare fiszki z decku
    Flashcard.objects.filter(deck=deck).delete()


    # tasowanie słówek
    shuffled_words = words.copy()
    random.shuffle(shuffled_words)


    cards = []

    for word, meaning in shuffled_words:

        cards.append(

            Flashcard(
                user=admin,
                deck=deck,
                word=word,
                meaning=meaning,
                is_public=True
            )

        )


    Flashcard.objects.bulk_create(cards)

    print(f'✔ Dodano {len(cards)} fiszek do {deck.name}')


print('✅ GOTOWE')