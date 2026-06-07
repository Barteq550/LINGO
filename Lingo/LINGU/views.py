from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.admin.views.decorators import staff_member_required
from deep_translator import GoogleTranslator
from nltk.corpus import wordnet
from django.db.models import Q
from .forms import FlashcardForm
from .models import Flashcard, Deck


def home(request):
    return render(request, 'LINGU/home.html')


def signup(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()
            login(request, user)

            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })


def decks(request):

    order = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']

    decks = sorted(
        Deck.objects.all(),
        key=lambda d: order.index(d.name.split()[-1])
    )

    return render(request, 'LINGU/decks.html', {
        'decks': decks
    })


def deck_detail(request, deck_id):

    deck = get_object_or_404(Deck, id=deck_id)

    cards = deck.cards.filter(is_public=True)

    return render(request, 'LINGU/deck_detail.html', {
        'deck': deck,
        'cards': cards
    })

@staff_member_required
def create_card(request):

    if request.method == 'POST':

        form = FlashcardForm(request.POST)

        if form.is_valid():

            card = form.save(commit=False)
            card.user = request.user
            card.save()

            return redirect('cards')

    else:
        form = FlashcardForm()

    return render(request, 'LINGU/create_card.html', {
        'form': form
    })


def cards(request):

    cards = Flashcard.objects.filter(
        Q(is_public=True) |
        Q(user=request.user)
    )

    return render(request, 'LINGU/cards.html', {
        'cards': cards
    })


def study(request):
    return render(request, 'LINGU/study.html')


def stats(request):
    return render(request, 'LINGU/stats.html')

def get_antonyms(word):

    antonyms = set()

    for syn in wordnet.synsets(word):

        for lemma in syn.lemmas():

            for antonym in lemma.antonyms():

                ant = antonym.name().replace('_', ' ')

                # pomiń dziwne wielowyrazowe frazy
                if len(ant.split()) > 2:
                    continue

                # pomiń bardzo długie wyrażenia
                if len(ant) > 20:
                    continue

                # pomiń identyczne słowo
                if ant.lower() == word.lower():
                    continue

                antonyms.add(ant)

    return list(antonyms)

def get_synonyms(word):

    synonyms = set()

    for syn in wordnet.synsets(word):

        for lemma in syn.lemmas():

            synonym = lemma.name().replace('_', ' ')

            if synonym.lower() == word.lower():
                continue

            if len(synonym.split()) > 2:
                continue

            if len(synonym) > 20:
                continue

            synonyms.add(synonym)

    return list(synonyms)
def dictionary(request):

    result = None

    if request.method == 'POST':

        word = request.POST.get('word').lower()

        translation = GoogleTranslator(
            source='en',
            target='pl'
        ).translate(word)

        synonyms = get_synonyms(word)

        antonyms = get_antonyms(word)

        result = {
            'word': word,

            'translation': translation,

            'synonyms': synonyms[:10] if synonyms else [],

            'antonyms': antonyms[:10] if antonyms else [],
        }

    return render(request, 'LINGU/dictionary.html', {
        'result': result
    })

def generate_card(request):

    if request.method == 'POST':

        word = request.POST.get('word')

        Flashcard.objects.create(
            user=request.user,
            deck=Deck.objects.first(),
            word=word,
            meaning="Automatyczne tłumaczenie"
        )

        return redirect('cards')

    return render(request, 'LINGU/generate_card.html')