from django.db.models import Count
from django.shortcuts import get_object_or_404, render

from .models import Idee


def liste(request):
    idees = Idee.objects.exclude(statut=Idee.Statut.ECARTEE)
    idees = idees.select_related("auteur").annotate(nb_votes=Count("votes"))
    idees = idees.order_by("-nb_votes", "-creee_le")
    return render(request, "idees/liste.html", {"idees": idees})


def detail(request, pk):
    idee = get_object_or_404(Idee, pk=pk)
    contexte = {"idee": idee, "nb_votes": idee.votes.count()}
    return render(request, "idees/detail.html", contexte)
