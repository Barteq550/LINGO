from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate
from PyDictionary import PyDictionary
from urllib3 import request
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

    cards = deck.cards.all()

    return render(request, 'LINGU/deck_detail.html', {
        'deck': deck,
        'cards': cards
    })
def create_card(request):

    if request.method == 'POST':
        form = FlashcardForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('cards')

    else:
        form = FlashcardForm()

    return render(request, 'LINGU/create_card.html', {
        'form': form
    })

def cards(request):
    cards = Flashcard.objects.all()
    return render(request, 'LINGU/cards.html', {
        'cards': cards})

def study(request):
    return render(request, 'LINGU/study.html')

def stats(request):
    return render(request, 'LINGU/stats.html')

dictionary_api = PyDictionary()

def dictionary(request):

    word = request.GET.get('word')
    meaning = None

    if word:
        meaning = dictionary_api.meaning(word)

    return render(request, 'LINGU/dictionary.html', {
        'meaning': meaning,
        'word': word
    })
def generate_card(request):

    def generate_card(request):
        if request.method == 'POST':
            word = request.POST.get('word')

        Flashcard.objects.create(
            word=word,
            meaning="Automatyczne tłumaczenie"
        )

        return redirect('cards')

    return render(request, 'LINGU/generate_card.html')