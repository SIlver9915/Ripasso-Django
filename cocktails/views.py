from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from cocktails.models import PuntoVendita
from cocktails.models import Cocktail
from cocktails import services
from django.views.generic import TemplateView
from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import user_passes_test

__all__ = [
    "PuntoVenditaCreateView",
    "PuntoVenditaDeleteView",
    "PuntoVenditaDetailView",
    "PuntoVenditaListView",
    "PuntoVenditaUpdateView",
]


class PuntoVenditaDetailView(DetailView):
    model = PuntoVendita


class PuntoVenditaListView(ListView):
    model = PuntoVendita


class PuntoVenditaCreateView(CreateView):
    model = PuntoVendita
    fields = [
        "nome",
        "indirizzo",
        "telefono",
        "capienza",
        "è_un_bar",
    ]
    template_name = "cocktails/puntovendita_new.html"

    def get_success_url(self):
        return reverse("puntovendita_detail", kwargs={"pk": self.object.pk})


class PuntoVenditaUpdateView(UpdateView):
    model = PuntoVendita
    fields = [
        "nome",
        "indirizzo",
        "telefono",
        "capienza",
        "è_un_bar",
    ]
    template_name = "cocktails/puntovendita_edit.html"

    def get_success_url(self):
        return reverse("puntovendita_detail", kwargs={"pk": self.object.pk})


class PuntoVenditaDeleteView(DeleteView):
    model = PuntoVendita

    success_url = reverse_lazy("puntovendita_list")


class CocktailListView(ListView):
    model = Cocktail
    template_name = "cocktails/cocktail_list.html"
    paginate_by = 10


class CocktailDetailView(DetailView):
    model = Cocktail
    template_name = "cocktails/cocktail_detail.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        cocktail = self.object
        api_data = None
        if cocktail.legacy_id:
            api_data = services.get_cocktail_by_id(cocktail.legacy_id)
        ingredients = []
        if api_data:
            for i in range(1, 16):
                ing = api_data.get(f"strIngredient{i}")
                meas = api_data.get(f"strMeasure{i}")
                if ing:
                    ingredients.append({"ingredient": ing, "measure": meas})
        ctx["api_data"] = api_data
        ctx["ingredients"] = ingredients
        return ctx


class CocktailUpdateView(UserPassesTestMixin, UpdateView):
    model = Cocktail
    fields = ["prezzo", "note"]
    template_name = "cocktails/cocktail_edit.html"

    def test_func(self):
        return self.request.user.is_staff

    def get_success_url(self):
        return reverse("cocktail_detail", kwargs={"pk": self.object.pk})


def cocktail_search(request):
    q = request.GET.get("q")
    results = []
    if q:
        api_results = services.search_cocktails(q)
        # annotate with local info if available
        local_map = {c.legacy_id: c for c in Cocktail.objects.filter(legacy_id__in=[r.get("idDrink") for r in api_results or []])}
        for r in api_results or []:
            lid = r.get("idDrink")
            local = local_map.get(lid)
            results.append({"api": r, "local": local})
    return render(request, "cocktails/cocktail_search.html", {"results": results, "q": q})


@require_POST
@user_passes_test(lambda u: u.is_staff)
def cocktail_create_from_api(request):
    legacy_id = request.POST.get("legacy_id")
    nome = request.POST.get("nome")
    if not legacy_id or not nome:
        return redirect("cocktail_search")
    # fetch details optionally
    api = services.get_cocktail_by_id(legacy_id)
    descr = api.get("strInstructions") if api else ""
    # create local record if not exists
    obj, created = Cocktail.objects.get_or_create(legacy_id=legacy_id, defaults={"nome": nome, "descrizione": descr})
    return redirect("cocktail_edit" if created else "cocktail_detail", pk=obj.pk)

