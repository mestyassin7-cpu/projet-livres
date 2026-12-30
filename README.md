# Ma bibliothèque (DS2 - ECUEF132)

Cherche des livres via l'API Open Library (gratuite, sans clé) et les garde dans `livres.json`.

## Lancer
Python 3, aucune installation : `python main.py`

## Menu
Afficher (avec total), ajouter (recherche en ligne), rechercher, supprimer, quitter.

## Fichiers
| Fichier | Rôle | Membre |
|---|---|---|
| api.py | accès à l'API | yassin  |
| stockage.py | fichier JSON et recherche | bechir |
| main.py | menu et saisies | bilel |

## Erreurs gérées
Pas de réseau, livre introuvable, saisie invalide, doublon, fichier abîmé ou non inscriptible.
