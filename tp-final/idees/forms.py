from django import forms

from .models import Idee


class IdeeForm(forms.ModelForm):
    message_court = "Le titre doit faire au moins 5 caractères."
    titre = forms.CharField(
        label="titre",
        min_length=5,
        max_length=120,
        error_messages={"min_length": message_court, "required": message_court},
    )

    class Meta:
        model = Idee
        fields = ["titre", "description"]
        labels = {"description": "description"}
