from django.contrib import admin
from django.urls import include, path

from reservations import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("etat/", views.etat, name="etat"),
    path("", include("reservations.urls")),
]
