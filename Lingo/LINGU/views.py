import random
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from deep_translator import GoogleTranslator
from nltk.corpus import wordnet
from django.db.models import Q
from .forms import FlashcardForm
from .models import Flashcard, Deck, Review, UserStats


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
@login_required
def create_card(request):

    if request.method == 'POST':

        form = FlashcardForm(request.POST)

        # zwykły user nie widzi deck/is_public
        if not request.user.is_superuser:

            form.fields.pop('deck', None)
            form.fields.pop('is_public', None)

        if form.is_valid():

            card = form.save(commit=False)

            card.user = request.user

            # =========================
            # ZWYKŁY USER
            # =========================
            if not request.user.is_superuser:

                # prywatna fiszka
                card.deck = None
                card.is_public = False

            # =========================
            # ADMIN
            # =========================
            else:

                # jeśli admin nie wybierze decka
                # -> fiszka prywatna
                if not card.deck:

                    card.is_public = False

            card.save()

            return redirect('cards')

    else:

        form = FlashcardForm()

        # ukrywanie pól dla zwykłego usera
        if not request.user.is_superuser:

            form.fields.pop('deck', None)
            form.fields.pop('is_public', None)

    return render(
        request,
        'LINGU/create_card.html',
        {
            'form': form
        }
    )
@login_required
def delete_card(request, card_id):

    card = get_object_or_404(
        Flashcard,
        id=card_id
    )

    # admin może usuwać wszystko
    if request.user.is_superuser:

        card.delete()

        return redirect('cards')

    # zwykły user tylko swoje prywatne
    if (
        card.user == request.user and
        card.is_public == False
    ):

        card.delete()

    return redirect('cards')
def edit_card(request, card_id):

    card = get_object_or_404(
        Flashcard,
        id=card_id
    )

    if request.method == 'POST':

        card.word = request.POST.get('word')
        card.meaning = request.POST.get('meaning')

        card.save()

        return redirect(
            'deck_detail',
            card.deck.id
        )

    return render(
        request,
        'LINGU/edit_card.html',
        {
            'card': card
        }
    )
def cards(request):

    cards = Flashcard.objects.filter(
        user=request.user,
        is_public=False
    )

    return render(request, 'LINGU/cards.html', {
        'cards': cards
    })
@login_required
def study(request):

    # =========================
    # START SESJI
    # =========================

    stats_obj, created = UserStats.objects.get_or_create(
        user=request.user
    )

    if stats_obj.session_start is None:

        stats_obj.session_start = timezone.now()
        stats_obj.save()

    level = request.GET.get('level')
    own = request.GET.get('own')

    cards = Flashcard.objects.none()

    # =========================
    # MOJE FISZKI
    # =========================

    if own == '1':

        cards = Flashcard.objects.filter(
            user=request.user,
            is_public=False
        )

    # =========================
    # PUBLICZNY DECK
    # =========================

    elif level:

        deck = get_object_or_404(
            Deck,
            name=f'Angielski {level}'
        )

        cards = Flashcard.objects.filter(
            deck=deck,
            is_public=True
        )

    # =========================
    # EKRAN WYBORU
    # =========================

    else:

        return render(
            request,
            'LINGU/study_select.html'
        )

    available_cards = cards.filter(
        next_review__lte=timezone.now()
    )

    if not available_cards.exists():

        return render(
            request,
            'LINGU/study.html',
            {
                'card': None,
                'message': 'Brak fiszek do powtórki.'
            }
        )

    result = None
    correct = None

    # =========================
    # POST
    # =========================

    if request.method == 'POST':

        action = request.POST.get('action')

        # =========================
        # NASTĘPNA FISZKA
        # =========================

        if action == 'next':

            available_cards = cards.filter(
                next_review__lte=timezone.now()
            )

            if available_cards.exists():

                card = random.choice(
                    list(available_cards)
                )

            else:

                card = None

            return render(
                request,
                'LINGU/study.html',
                {
                    'card': card
                }
            )

        # =========================
        # SPRAWDZENIE ODPOWIEDZI
        # =========================

        card_id = request.POST.get(
            'card_id'
        )

        card = get_object_or_404(
            Flashcard,
            id=card_id
        )

        answer = request.POST.get(
            'answer',
            ''
        ).strip().lower()

        translations = [

            t.strip().lower()

            for t in card.meaning.split(',')
        ]

        # =========================
        # POPRAWNA
        # =========================

        if answer in translations:

            result = 'correct'

            card.repetitions += 1

            if card.interval == 1:

                card.interval = 2

            else:

                card.interval *= 2

            if card.repetitions >= 7:

                card.status = 'mastered'

            elif card.repetitions >= 3:

                card.status = 'review'

            else:

                card.status = 'learning'

            card.wrong_streak = 0

            card.last_review = timezone.now()

            card.next_review = (
                timezone.now() +
                timezone.timedelta(
                    seconds=10 * card.interval
                )
            )

            card.save()

            Review.objects.create(
                user=request.user,
                flashcard=card,
                is_correct=True
            )

        # =========================
        # BŁĘDNA
        # =========================

        else:

            result = 'wrong'

            card.repetitions = 0

            card.interval = 1

            card.status = 'learning'

            card.wrong_streak += 1

            card.last_review = timezone.now()

            card.next_review = (
                timezone.now() +
                timezone.timedelta(
                    seconds=5
                )
            )

            card.save()

            Review.objects.create(
                user=request.user,
                flashcard=card,
                is_correct=False
            )

            correct = card.meaning

        # =========================
        # ZAPIS CZASU SESJI
        # =========================

        if stats_obj.session_start:

            seconds = int(
                (
                    timezone.now() -
                    stats_obj.session_start
                ).total_seconds()
            )

            stats_obj.total_study_time += seconds

            stats_obj.session_start = timezone.now()

            stats_obj.save()

        return render(
            request,
            'LINGU/study.html',
            {
                'card': card,
                'result': result,
                'correct': correct
            }
        )

    # =========================
    # GET
    # =========================

    card = random.choice(
        list(available_cards)
    )

    return render(
        request,
        'LINGU/study.html',
        {
            'card': card
        }
    )
@login_required
def end_study_session(request):

    stats_obj, created = UserStats.objects.get_or_create(
        user=request.user
    )

    if stats_obj.session_start:

        seconds = int(
            (
                timezone.now() -
                stats_obj.session_start
            ).total_seconds()
        )

        stats_obj.total_study_time += seconds

        stats_obj.session_start = None

        stats_obj.save()

    return redirect('stats')
def stats(request):

    total_cards = Flashcard.objects.filter(
        user=request.user
    ).count()

    total_reviews = Review.objects.filter(
        user=request.user
    ).count()

    correct_reviews = Review.objects.filter(
        user=request.user,
        is_correct=True
    ).count()

    wrong_reviews = Review.objects.filter(
        user=request.user,
        is_correct=False
    ).count()

    accuracy = 0

    if total_reviews > 0:

        accuracy = round(
            correct_reviews / total_reviews * 100,
            1
        )

    # =================================
    # CZAS NAUKI
    # =================================

    stats_obj, created = UserStats.objects.get_or_create(
        user=request.user
    )

    total_seconds = stats_obj.total_study_time

    if stats_obj.session_start:

        current_seconds = int(
            (
                timezone.now() -
                stats_obj.session_start
            ).total_seconds()
        )

    else:

        current_seconds = 0

    # formatowanie czasu

    def format_time(seconds):

        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60

        return f"{hours}h {minutes}m {secs}s"

    total_study_time = format_time(
        total_seconds
    )

    current_session_time = format_time(
        current_seconds
    )

    # =================================
    # ADMIN PANEL
    # =================================

    users_stats = []

    if request.user.is_superuser:

        users = User.objects.all()

        for user in users:

            reviews = Review.objects.filter(
                user=user
            )

            total = reviews.count()

            correct = reviews.filter(
                is_correct=True
            ).count()

            acc = 0

            if total > 0:

                acc = round(
                    correct / total * 100,
                    1
                )

            user_stats, created = UserStats.objects.get_or_create(
                user=user
            )

            users_stats.append({

                'username': user.username,

                'cards': Flashcard.objects.filter(
                    user=user
                ).count(),

                'reviews': total,

                'accuracy': acc,

                'study_time': format_time(
                    user_stats.total_study_time
                )

            })

    return render(
        request,
        'LINGU/stats.html',
        {
            'total_cards': total_cards,
            'total_reviews': total_reviews,
            'correct_reviews': correct_reviews,
            'wrong_reviews': wrong_reviews,
            'accuracy': accuracy,

            'total_study_time': total_study_time,
            'current_session_time': current_session_time,

            'users_stats': users_stats
        }
    )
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