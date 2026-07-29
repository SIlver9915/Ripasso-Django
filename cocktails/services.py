import requests

BASE = "https://www.thecocktaildb.com/api/json/v1/1"


def search_cocktails(query: str):
    """Search cocktails by name using TheCocktailDB API."""
    url = f"{BASE}/search.php"
    resp = requests.get(url, params={"s": query}, timeout=5)
    resp.raise_for_status()
    data = resp.json()
    return data.get("drinks") or []


def get_cocktail_by_id(legacy_id: str):
    """Get cocktail details by legacy id (`idDrink`)."""
    url = f"{BASE}/lookup.php"
    resp = requests.get(url, params={"i": legacy_id}, timeout=5)
    resp.raise_for_status()
    data = resp.json()
    drinks = data.get("drinks")
    if not drinks:
        return None
    return drinks[0]
