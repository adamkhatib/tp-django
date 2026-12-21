from dataclasses import asdict

from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import render

from .catalogue import MaterielIntrouvable, chercher, compter_par_categorie, filtrer
from .decorateurs import chronometrer


def etat(request):
    return HttpResponse("OK", content_type="text/plain")


@chronometrer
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


def liste(request):
    materiels = []
    for materiel in filtrer():
        materiels.append(asdict(materiel))

    return JsonResponse({"materiels": materiels})


def detail(request, reference):
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        return JsonResponse({"erreur": "Matériel inconnu"}, status=404)

    return JsonResponse(asdict(materiel))


def page_404(request, exception):
    return render(request, "reservations/404.html", status=404)
