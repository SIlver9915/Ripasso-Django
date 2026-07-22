from django.urls import path

from cocktails.views import PuntoVenditaDetailView, PuntoVenditaListView

urlpatterns = [
    path("punto-vendita/", PuntoVenditaListView.as_view(), name="puntovendita_list"),
    path(
        "punto-vendita/<int:pk>/",
        PuntoVenditaDetailView.as_view(),
        name="puntovendita_detail",
    ),
]
