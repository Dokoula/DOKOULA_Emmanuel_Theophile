from django.urls import path
from . import views

urlpatterns = [
    path('',                   views.liste_livres,          name='liste_livres'),
    path('livre/<int:pk>/',    views.detail_livre,         name='detail_livre'),
    path('ajouter/',           views.ajouter_livre,         name='ajouter_livre'),
    path('modifier/<int:pk>/', views.modifier_livre,       name='modifier_livre'),
    path('supprimer/<int:pk>/',views.supprimer_livre,      name='supprimer_livre'),
    path('emprunter/<int:pk>/',views.emprunter_livre,      name='emprunter_livre'),
    path('retourner/<int:pk>/',views.retourner_livre,      name='retourner_livre'),
]