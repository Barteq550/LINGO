from LINGU.models import Deck, Flashcard
from django.contrib.auth.models import User
import random


# SUPERUSER / ADMIN
admin = User.objects.filter(is_superuser=True).first()


# DECKI
levels = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']


# SŁÓWKA
words = {

    'A1': [
        ('apple', 'jabłko'),
        ('dog', 'pies'),
        ('cat', 'kot'),
        ('house', 'dom'),
        ('water', 'woda'),
        ('book', 'książka'),
        ('car', 'samochód'),
        ('school', 'szkoła'),
        ('friend', 'przyjaciel'),
        ('food', 'jedzenie'),
    ],

    'A2': [
        ('travel', 'podróż'),
        ('holiday', 'wakacje'),
        ('restaurant', 'restauracja'),
        ('airport', 'lotnisko'),
        ('message', 'wiadomość'),
        ('weather', 'pogoda'),
        ('village', 'wieś'),
        ('kitchen', 'kuchnia'),
        ('window', 'okno'),
        ('teacher', 'nauczyciel'),
    ],

    'B1': [
        ('improve', 'poprawiać'),
        ('decision', 'decyzja'),
        ('success', 'sukces'),
        ('knowledge', 'wiedza'),
        ('future', 'przyszłość'),
        ('support', 'wsparcie'),
        ('experience', 'doświadczenie'),
        ('culture', 'kultura'),
        ('performance', 'wydajność'),
        ('confidence', 'pewność siebie'),
    ],

    'B2': [
        ('achievement', 'osiągnięcie'),
        ('environment', 'środowisko'),
        ('responsibility', 'odpowiedzialność'),
        ('communication', 'komunikacja'),
        ('development', 'rozwój'),
        ('relationship', 'relacja'),
        ('challenge', 'wyzwanie'),
        ('opportunity', 'okazja'),
        ('solution', 'rozwiązanie'),
        ('independence', 'niezależność'),
    ],

    'C1': [
        ('comprehensive', 'kompleksowy'),
        ('controversial', 'kontrowersyjny'),
        ('assumption', 'założenie'),
        ('perspective', 'perspektywa'),
        ('awareness', 'świadomość'),
        ('interpretation', 'interpretacja'),
        ('substantial', 'znaczący'),
        ('inevitable', 'nieunikniony'),
        ('consistent', 'spójny'),
        ('sophisticated', 'zaawansowany'),
    ],

    'C2': [
        ('ubiquitous', 'wszechobecny'),
        ('meticulous', 'drobiazgowy'),
        ('unprecedented', 'bezprecedensowy'),
        ('ambiguous', 'dwuznaczny'),
        ('coherent', 'spójny'),
        ('contemplate', 'rozważać'),
        ('deteriorate', 'pogarszać się'),
        ('predominant', 'dominujący'),
        ('eloquent', 'elokwentny'),
        ('profound', 'głęboki'),
    ]
}


# TWORZENIEFISZEK
for level in levels:

    deck = Deck.objects.get(
    name=f'Angielski {level}'
)

    base_words = words[level]

    # POWIELANIE DO 60 FISZEK
    generated_cards = []

    for i in range(60):

        word, meaning = random.choice(base_words)

        generated_cards.append(
            Flashcard(
                user=admin,
                deck=deck,
                word=f'{word}_{i+1}',
                meaning=meaning,
                is_public=True
            )
        )

    Flashcard.objects.bulk_create(generated_cards)

    print(f'✔ Dodano 60 fiszek do {deck.name}')

print('DONE')