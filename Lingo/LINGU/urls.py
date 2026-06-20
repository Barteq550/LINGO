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
    path('logout/',LogoutView.as_view(next_page='/'),name='logout'),
    path('create-card/', views.create_card, name='create_card'),
    path('card/<int:card_id>/edit/',views.edit_card,name='edit_card'),
    path('end-study/',views.end_study_session,name='end_study_session'),
    path('delete-card/<int:card_id>/', views.delete_card, name='delete_card'),
    path('accounts/signup/', views.signup, name='signup'),
    path('dictionary/', views.dictionary, name='dictionary'),
]