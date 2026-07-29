from django.db import models

__all__ = [
    "Cocktail",
    "PuntoVendita",
]


class Cocktail(models.Model):
    nome = models.CharField(max_length=200)
    descrizione = models.TextField()
    immagine = models.ImageField(upload_to="cocktails", blank=True, null=True)
    # id del cocktail nel sistema legacy (TheCocktailDB `idDrink`)
    legacy_id = models.CharField(max_length=50, blank=True, null=True, unique=True)
    # Informazioni aggiuntive richieste dal sistema (non presenti nel legacy)
    prezzo = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    note = models.TextField(blank=True, null=True)


class PuntoVendita(models.Model):
    nome = models.CharField(max_length=200)
    indirizzo = models.CharField(max_length=1024)
    telefono = models.CharField(max_length=20)
    capienza = models.IntegerField(blank=True, null=True)
    è_un_bar = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Punti Vendita"

    def __str__(self):
        return f"{self.nome} ({'bar' if self.è_un_bar else 'ristorante'})"
