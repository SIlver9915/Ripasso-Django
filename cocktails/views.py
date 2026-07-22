from django.views.generic import DetailView, ListView

from cocktails.models import PuntoVendita

__all__ = [
    "PuntoVenditaDetailView",
    "PuntoVenditaListView",
]


class PuntoVenditaDetailView(DetailView):
    model = PuntoVendita


class PuntoVenditaListView(ListView):
    model = PuntoVendita
