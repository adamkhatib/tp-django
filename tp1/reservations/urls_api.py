from django.urls import path

from . import views

app_name = "api"

urlpatterns = [
    path("materiels/", views.liste, name="liste"),
    path("materiels/<reference:reference>/", views.detail, name="detail"),
]
