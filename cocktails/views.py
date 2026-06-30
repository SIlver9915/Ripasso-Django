from django.views.generic import ListView

from cocktails.models import PuntoVendita

__all__ = [
    "PuntoVenditaListView",
]


class PuntoVenditaListView(ListView):
    model = PuntoVendita
