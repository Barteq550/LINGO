from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.home, name='home'),

    path('decks/', views.decks, name='decks'),
    path('deck/<int:deck_id>/', views.deck_detail, name='deck_detail'),

    path('cards/', views.cards, name='cards'),
    path('study/', views.study, name='study'),
    path('stats/', views.stats, name='stats'),

    path(
        'logout/',
        LogoutView.as_view(next_page='/'),
        name='logout'
    ),

    path('create-card/', views.create_card, name='create_card'),
    path('generate-card/', views.generate_card, name='generate_card'),

    path('accounts/signup/', views.signup, name='signup'),

    path('dictionary/', views.dictionary, name='dictionary'),
]