from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Livre, Emprunt

def liste_livres(request):
    livres = Livre.objects.all()
    nb_disponibles = sum(1 for livre in livres if livre.est_disponible)
    return render(request, 'gestion_livre/liste_livres.html', {
        'livres': livres,
        'nb_disponibles': nb_disponibles
    })
def detail_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    return render(request, 'gestion_livre/detail_livre.html', {'livre': livre})
def ajouter_livre(request):
    if request.method == 'POST':
        titre = request.POST.get('titre', '').strip()
        auteur = request.POST.get('auteur', '').strip()
        isbn = request.POST.get('isbn', '').strip() or None

        if titre and auteur:
            Livre.objects.create(titre=titre, auteur=auteur, isbn=isbn)
            messages.success(request, "Livre ajouté avec succès.")
            return redirect('liste_livres')
        else:
            messages.error(request, "Le titre et l'auteur sont obligatoires.")

    return render(request, 'gestion_livre/ajouter_livre.html')
def modifier_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == 'POST':
        livre.titre = request.POST.get('titre', livre.titre).strip()
        livre.auteur = request.POST.get('auteur', livre.auteur).strip()
        livre.isbn = request.POST.get('isbn', livre.isbn).strip() or None
        livre.save()
        messages.success(request, "Livre modifié avec succès.")
        return redirect('liste_livres')
    return render(request, 'gestion_livre/modifier_livre.html', {'livre': livre})
def supprimer_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == 'POST':
        titre = livre.titre
        livre.delete()
        messages.success(request, f"Le livre « {titre} » a été supprimé.")
        return redirect('liste_livres')
    return render(request, 'gestion_livre/confirmer_suppression.html', {'livre': livre})
def emprunter_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if livre.est_disponible:
        Emprunt.objects.create(livre=livre)
        messages.success(request, f"« {livre.titre} » a été emprunté.")
    else:
        messages.error(request, "Ce livre est déjà emprunté.")
    return redirect('detail_livre', pk=pk)
def retourner_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    emprunt_en_cours = livre.emprunts.filter(date_retour__isnull=True).first()

    if emprunt_en_cours:
        emprunt_en_cours.date_retour = timezone.now().date()
        emprunt_en_cours.save()
        messages.success(request, f"« {livre.titre} » a été retourné.")
    else:
        messages.error(request, "Aucun emprunt en cours pour ce livre.")

    return redirect('detail_livre', pk=pk)