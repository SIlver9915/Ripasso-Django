from django.contrib import admin

from cocktails.models import Cocktail, PuntoVendita


@admin.register(Cocktail)
class CocktailAdmin(admin.ModelAdmin):
	list_display = ("nome", "legacy_id", "prezzo")
	search_fields = ("nome", "legacy_id")
	readonly_fields = ()


@admin.register(PuntoVendita)
class PuntoVenditaAdmin(admin.ModelAdmin):
	list_display = ("nome", "indirizzo", "telefono")
