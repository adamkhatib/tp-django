from functools import wraps
from time import perf_counter


def chronometrer(vue):
    @wraps(vue)
    def mesurer(request, *args, **kwargs):
        debut = perf_counter()
        reponse = vue(request, *args, **kwargs)
        duree = (perf_counter() - debut) * 1000
        reponse["X-Duree-ms"] = str(round(duree, 2))
        return reponse

    return mesurer
