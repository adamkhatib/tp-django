from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse


class Categorie(models.Model):
    nom = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class MaterielQuerySet(models.QuerySet):
    def libres(self, debut, fin):
        reservations = Reservation.objects.actives().chevauchant(debut, fin)
        occupes = reservations.values_list("materiel_id", flat=True)
        return self.filter(etat="en_service").exclude(id__in=occupes)


class Materiel(models.Model):
    objects = MaterielQuerySet.as_manager()

    reference = models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(r"^[A-Z]{3}-[0-9]{4}$")],
    )
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    categorie = models.ForeignKey(
        Categorie, on_delete=models.PROTECT, related_name="materiels"
    )
    etat = models.CharField(
        max_length=20,
        choices=[
            ("en_service", "En service"),
            ("maintenance", "En maintenance"),
            ("retire", "Retiré"),
        ],
        default="en_service",
    )

    class Meta:
        ordering = ["nom", "reference"]

    def __str__(self):
        return f"{self.nom} ({self.reference})"

    def get_absolute_url(self):
        return reverse("reservations:materiel", args=[self.reference])

    def en_dict(self):
        return {
            "reference": self.reference,
            "nom": self.nom,
            "categorie": self.categorie.slug,
            "en_service": self.etat == "en_service",
        }


class ReservationQuerySet(models.QuerySet):
    def actives(self):
        return self.filter(statut__in=["en_attente", "validee"])

    def chevauchant(self, debut, fin):
        return self.filter(debut__lte=fin, fin__gte=debut)


class Reservation(models.Model):
    objects = ReservationQuerySet.as_manager()

    materiel = models.ForeignKey(
        Materiel, on_delete=models.PROTECT, related_name="reservations"
    )
    emprunteur = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reservations"
    )
    debut = models.DateField()
    fin = models.DateField()
    motif = models.CharField(max_length=200)
    statut = models.CharField(
        max_length=20,
        choices=[
            ("en_attente", "en attente"),
            ("validee", "validée"),
            ("refusee", "refusée"),
            ("annulee", "annulée"),
        ],
        default="en_attente",
    )
    creee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(fin__gte=models.F("debut")),
                name="fin_apres_ou_egale_au_debut",
            )
        ]
