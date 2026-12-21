from django.contrib import admin
from django.urls import include, path, register_converter

from reservations import views
from reservations.convertisseurs import ReferenceConverter

register_converter(ReferenceConverter, "reference")

handler404 = views.page_404

urlpatterns = [
    path("admin/", admin.site.urls),
    path("etat/", views.etat, name="etat"),
    path("api/", include("reservations.urls_api")),
    path("", include("reservations.urls")),
]
