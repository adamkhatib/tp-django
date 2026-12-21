from django.http import Http404, HttpResponse
from django.shortcuts import render

from .catalogue import MaterielIntrouvable, chercher, compter_par_categorie, filtrer


def etat(request):
    return HttpResponse("OK", content_type="text/plain")


def catalogue(request):
    q = request.GET.get("q", "")
    contexte = {
        "titre": "catalogue du matériel",
        "materiels": filtrer(texte=q),
        "categories": compter_par_categorie(),
        "q": q,
    }
    return render(request, "reservations/catalogue.html", contexte)


def par_categorie(request, categorie):
    categories = compter_par_categorie()
    if categorie not in categories:
        raise Http404

    contexte = {
        "titre": categorie,
        "materiels": filtrer(categorie=categorie),
        "categories": categories,
    }
    return render(request, "reservations/catalogue.html", contexte)


def fiche(request, reference):
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable as erreur:
        raise Http404 from erreur

    return render(request, "reservations/materiel.html", {"materiel": materiel})
