from django.db.models import Count, Q

from .models import Categorie, Materiel


class MaterielIntrouvable(Exception):
    """Aucun matériel ne porte cette référence."""


def chercher(reference: str) -> Materiel:
    try:
        return Materiel.objects.get(reference=reference)
    except Materiel.DoesNotExist as erreur:
        raise MaterielIntrouvable(reference) from erreur


def filtrer(*, texte: str = "", categorie: str = ""):
    materiels = Materiel.objects.select_related("categorie")
    texte = texte.strip().lower()

    if texte:
        materiels = materiels.filter(
            Q(nom__icontains=texte) | Q(reference__icontains=texte)
        )
    if categorie:
        materiels = materiels.filter(categorie__slug=categorie)

    return materiels


def compter_par_categorie() -> dict[str, int]:
    resultat = {}
    categories = Categorie.objects.annotate(nombre=Count("materiels"))
    for categorie in categories:
        resultat[categorie.slug] = categorie.nombre
    return resultat
