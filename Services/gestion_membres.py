from Models.membre import Membre

def ajouter_membre(groupe, nom):
    """Ajoute un membre au groupe."""

    if not isinstance(nom, str) or not nom.strip():
        raise ValueError("Le nom du membre ne peut pas être vide.")
    
    nom = nom.strip()

    # Vérification de l'unicité du nom
    for membre in groupe.membres:
        if membre.nom.casefold() == nom.casefold():
            raise ValueError(f"Le membre '{nom}' existe déjà.")

    # Génération automatique de l'identifiant
    nouvel_id = max(
        (membre.id for membre in groupe.membres),
        default=0
    ) + 1

    nouveau_membre = Membre(nouvel_id, nom)
    groupe.membres.append(nouveau_membre)
    return nouveau_membre


def rechercher_membre(groupe, membre_id):
    for membre in groupe.membres:
        if membre.id == membre_id:
            return membre
    return None


def supprimer_membre(groupe, membre_id):
    """
    Supprime un membre s'il n'est référencé dans aucune dépense.

    Cette règle sera adaptée ensuite pour tenir compte des dépenses réglées et non réglées.
    """

    membre = rechercher_membre(groupe, membre_id)

    if membre is None:
        raise ValueError("Membre introuvable.")
    for depense in groupe.depenses:
        if depense.payeur_id == membre_id:
            raise ValueError(
                "Impossible de supprimer ce membre : "
                "il est payeur dans une dépense."
            )

        if membre_id in depense.beneficiaires_ids:
            raise ValueError(
                "Impossible de supprimer ce membre : "
                "il est bénéficiaire d'une dépense."
            )

    groupe.membres.remove(membre)
    return membre


def lister_membres(groupe):
    return groupe.membres
