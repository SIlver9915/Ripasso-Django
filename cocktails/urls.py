from django.urls import path

from cocktails.views import (
    PuntoVenditaCreateView,
    PuntoVenditaDeleteView,
    PuntoVenditaDetailView,
    PuntoVenditaListView,
    PuntoVenditaUpdateView,
    CocktailListView,
    CocktailDetailView,
    CocktailUpdateView,
    cocktail_search,
    cocktail_create_from_api,
)

urlpatterns = [
    path("punto-vendita/", PuntoVenditaListView.as_view(), name="puntovendita_list"),
    path(
        "punto-vendita/<int:pk>/",
        PuntoVenditaDetailView.as_view(),
        name="puntovendita_detail",
    ),
    path(
        "punto-vendita/<int:pk>/edit/",
        PuntoVenditaUpdateView.as_view(),
        name="puntovendita_edit",
    ),
    path(
        "punto-vendita/<int:pk>/delete/",
        PuntoVenditaDeleteView.as_view(),
        name="puntovendita_delete",
    ),
    path(
        "punto-vendita/new/",
        PuntoVenditaCreateView.as_view(),
        name="puntovendita_new",
    ),
    # Cocktails
    path("cocktails/", CocktailListView.as_view(), name="cocktail_list"),
    path("cocktails/<int:pk>/", CocktailDetailView.as_view(), name="cocktail_detail"),
    path("cocktails/<int:pk>/edit/", CocktailUpdateView.as_view(), name="cocktail_edit"),
    path("cocktails/search/", cocktail_search, name="cocktail_search"),
    path("cocktails/create-from-api/", cocktail_create_from_api, name="cocktail_create_from_api"),
]
