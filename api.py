"""Accès à l'API Open Library (gratuite, sans clé). Responsable : membre 1."""
import json
import urllib.error
import urllib.parse
import urllib.request

URL = "https://openlibrary.org/search.json"


class ErreurAPI(Exception):
    """Problème de réseau ou réponse inutilisable."""


def chercher_en_ligne(titre):
    """Renvoie au maximum 5 livres correspondant au titre."""
    parametres = urllib.parse.urlencode(
        {"q": titre, "limit": 5, "fields": "key,title,author_name,first_publish_year"}
    )
    requete = urllib.request.Request(
        f"{URL}?{parametres}", headers={"User-Agent": "projet-etudiant-DS2"}
    )
    try:
        with urllib.request.urlopen(requete, timeout=15) as reponse:
            donnees = json.load(reponse)
    except (urllib.error.URLError, OSError):
        raise ErreurAPI("Pas de réseau ou serveur indisponible.")
    except ValueError:
        raise ErreurAPI("Réponse de l'API illisible.")

    livres = []
    for doc in donnees.get("docs", []):
        livres.append({
            "id": doc.get("key", ""),
            "titre": doc.get("title", "Sans titre"),
            "auteur": ", ".join(doc.get("author_name", [])) or "Inconnu",
            "annee": doc.get("first_publish_year"),
        })
    return livres
