import logging

from django.db import transaction

from .catalogue import MaterielIntrouvable
from .models import Materiel, Reservation

journal = logging.getLogger(__name__)


class MaterielIndisponible(Exception):
    pass


@transaction.atomic
def reserver(*, reference, emprunteur, debut, fin, motif):
    try:
        materiel = Materiel.objects.select_for_update().get(reference=reference)
    except Materiel.DoesNotExist as erreur:
        raise MaterielIntrouvable(reference) from erreur

    demandes = materiel.reservations.actives().chevauchant(debut, fin)
    if materiel.etat != "en_service" or demandes.exists():
        journal.warning("réservation refusée pour %s", reference)
        raise MaterielIndisponible(reference)

    reservation = Reservation.objects.create(
        materiel=materiel,
        emprunteur=emprunteur,
        debut=debut,
        fin=fin,
        motif=motif,
    )
    journal.info("demande créée pour %s", reference)
    return reservation
