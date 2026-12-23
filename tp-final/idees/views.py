from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render

from .forms import IdeeForm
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
