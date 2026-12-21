from django.http import HttpResponse


def etat(request):
    return HttpResponse("OK", content_type="text/plain")
