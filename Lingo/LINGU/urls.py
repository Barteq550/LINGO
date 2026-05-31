from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('decks/', views.decks, name='decks'),
    path('cards/', views.cards, name='cards'),
    path('study/', views.study, name='study'),
    path('stats/', views.stats, name='stats'),
    path('create-card/', views.create_card, name='create_card'),
]