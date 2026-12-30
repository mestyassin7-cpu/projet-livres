"""Lecture, écriture et exploitation de la collection. Responsable : membre 2."""
import json
import os

FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "livres.json")


def charger():
    """Relit la collection au démarrage. Un fichier abîmé est mis de côté."""
    if not os.path.exists(FICHIER):
        return []
    try:
        with open(FICHIER, encoding="utf-8") as f:
            livres = json.load(f)
        if not isinstance(livres, list):
            raise ValueError
        return livres
    except (ValueError, OSError):
        print("Attention : livres.json illisible, copie gardée dans livres.json.bak")
        try:
            os.replace(FICHIER, FICHIER + ".bak")
        except OSError:
            pass
        return []


def sauvegarder(livres):
    """Enregistre la collection. Renvoie False en cas d'échec."""
    try:
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(livres, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


def ajouter(livres, livre):
    """Ajoute un livre s'il n'est pas déjà présent."""
    if any(l["id"] == livre["id"] for l in livres):
        return False
    livres.append(livre)
    return True


def rechercher(livres, mot):
    """Cherche un mot dans les titres et les auteurs."""
    mot = mot.lower()
    return [l for l in livres
            if mot in l["titre"].lower() or mot in l["auteur"].lower()]
