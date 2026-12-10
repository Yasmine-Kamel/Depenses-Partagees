from Models import groupe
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
    - Un membre ayant au moins une dépense non réglée ne peut pas être supprimé.
    - Un membre dont toutes les dépenses sont réglées peut être supprimé.
    - Un membre qui ne figure dans aucune dépense peut être supprimé normalement."""
    membre = rechercher_membre(groupe, membre_id)

    # Rechercher les dépenses non réglées
    depenses_non_reglees = [
        depense
        for depense in groupe.depenses
        if not depense.reglee
        and (
            depense.payeur_id == membre_id
            or membre_id in depense.beneficiaires_ids
        )
    ]

    if depenses_non_reglees:
        raise ValueError(
            f"Impossible de supprimer {membre.nom} : "
            f"il possède {len(depenses_non_reglees)} "
            "dépense(s) non réglée(s)."
        )
    return membre


def lister_membres(groupe):
    return groupe.membres
