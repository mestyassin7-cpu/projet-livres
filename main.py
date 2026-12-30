"""Programme principal : menu en console. Responsable : membre 3."""
import api
import stockage


def afficher(livres):
    if not livres:
        print("Aucun livre.")
        return
    for numero, l in enumerate(livres, start=1):
        print(f"{numero}. {l['titre']} - {l['auteur']} ({l['annee'] or '?'})")


def demander_texte(message):
    texte = input(message).strip()
    if not texte:
        print("Saisie vide.")
    return texte


def demander_numero(maximum):
    """Renvoie un index valide, ou None (annulation / saisie invalide)."""
    saisie = input("Numéro (0 pour annuler) : ").strip()
    if saisie == "0":
        return None
    try:
        numero = int(saisie)
    except ValueError:
        print("Il faut taper un nombre.")
        return None
    if 1 <= numero <= maximum:
        return numero - 1
    print("Numéro hors liste.")
    return None


def menu_ajouter(livres):
    titre = demander_texte("Titre à chercher en ligne : ")
    if len(titre) < 3:
        print("Tapez au moins 3 caractères.")
        return
    try:
        resultats = api.chercher_en_ligne(titre)
    except api.ErreurAPI as erreur:
        print(erreur)
        return
    if not resultats:
        print("Livre introuvable.")
        return
    afficher(resultats)
    index = demander_numero(len(resultats))
    if index is None:
        return
    if not stockage.ajouter(livres, resultats[index]):
        print("Ce livre est déjà dans la collection.")
    elif stockage.sauvegarder(livres):
        print("Livre ajouté et enregistré.")
    else:
        print("Erreur : impossible d'écrire le fichier.")


def menu_supprimer(livres):
    afficher(livres)
    if not livres:
        return
    index = demander_numero(len(livres))
    if index is not None:
        retire = livres.pop(index)
        if stockage.sauvegarder(livres):
            print(f"Supprimé : {retire['titre']}")
        else:
            print("Erreur : impossible d'écrire le fichier.")


def main():
    livres = stockage.charger()
    print(f"{len(livres)} livre(s) chargé(s).")
    while True:
        print("\n1. Afficher  2. Ajouter  3. Rechercher  4. Supprimer  0. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            afficher(livres)
            print(f"Total : {len(livres)}")
        elif choix == "2":
            menu_ajouter(livres)
        elif choix == "3":
            mot = demander_texte("Titre ou auteur : ")
            if mot:
                afficher(stockage.rechercher(livres, mot))
        elif choix == "4":
            menu_supprimer(livres)
        elif choix == "0":
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu revoir.")
