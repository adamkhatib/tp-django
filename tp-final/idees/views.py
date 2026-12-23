import logging

from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import IdeeForm
from .models import Idee, Vote

journal = logging.getLogger("idees")


def liste(request):
    idees = Idee.objects.exclude(statut=Idee.Statut.ECARTEE)
    idees = idees.select_related("auteur").annotate(nb_votes=Count("votes"))
    idees = idees.order_by("-nb_votes", "-creee_le")
    return render(request, "idees/liste.html", {"idees": idees})


def detail(request, pk):
    idee = get_object_or_404(Idee, pk=pk)
    contexte = {"idee": idee, "nb_votes": idee.votes.count()}
    return render(request, "idees/detail.html", contexte)


@login_required
def proposer(request):
    if request.method == "POST":
        form = IdeeForm(request.POST)
        if form.is_valid():
            idee = form.save(commit=False)
            idee.auteur = request.user
            idee.save()
            messages.success(request, "ton idée a bien été ajoutée.")
            return redirect("idees:detail", pk=idee.pk)
    else:
        form = IdeeForm()

    return render(request, "idees/formulaire.html", {"form": form})


@require_POST
@login_required
def voter(request, pk):
    idee = get_object_or_404(Idee, pk=pk)
    if idee.auteur == request.user:
        raise PermissionDenied

    vote, cree = Vote.objects.get_or_create(idee=idee, votant=request.user)
    if not cree:
        messages.info(request, "tu as déjà voté pour cette idée.")

    return redirect("idees:detail", pk=idee.pk)


@permission_required("idees.moderer_idee", raise_exception=True)
def moderation(request):
    idees = Idee.objects.filter(statut=Idee.Statut.PROPOSEE)
    return render(request, "idees/moderation.html", {"idees": idees})


@permission_required("idees.moderer_idee", raise_exception=True)
@require_POST
def statut(request, pk):
    idee = get_object_or_404(Idee, pk=pk)
    choix = request.POST.get("statut")
    if choix not in [Idee.Statut.RETENUE, Idee.Statut.ECARTEE]:
        return HttpResponseBadRequest("statut invalide")

    idee.statut = choix
    idee.save()
    journal.info(f"{request.user.username} a choisi {choix} pour l'idée {pk}")
    return redirect("idees:moderation")
