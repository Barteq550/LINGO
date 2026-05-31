from django.shortcuts import render, redirect
from .forms import FlashcardForm
from .models import Flashcard

def home(request):
    return render(request, 'LINGU/home.html')

def decks(request):
    return render(request, 'LINGU/decks.html')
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