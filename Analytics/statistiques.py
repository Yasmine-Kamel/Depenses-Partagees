
from collections import defaultdict


def calculer_total_depenses(groupe):
    """Retourne le total de toutes les dépenses en millimes."""
    return sum(
        depense.montant_millimes
        for depense in groupe.depenses
    )


def calculer_depenses_par_membre(groupe):
    """
    Retourne deux dictionnaires :
    - total payé par chaque membre
    - part due par chaque membre

    Les clés sont les identifiants des membres.
    Les valeurs sont en millimes.
    """
    total_paye = {membre.id: 0 for membre in groupe.membres}
    total_du = {membre.id: 0 for membre in groupe.membres}

    for depense in groupe.depenses:
        montant = depense.montant_millimes

        # Ajouter le montant au total payé par le payeur
        total_paye[depense.payeur_id] += montant

        # Répartir la dépense entre les bénéficiaires
        beneficiaires = depense.beneficiaires_ids
        nombre = len(beneficiaires)

        if nombre == 0:
            continue

        part = montant // nombre
        reste = montant % nombre

        for i, membre_id in enumerate(beneficiaires):
            montant_du = part

            # Le premier bénéficiaire reçoit le reste
            if i == 0:
                montant_du += reste

            total_du[membre_id] += montant_du

    return total_paye, total_du


def calculer_depenses_par_categorie(groupe):
    """Retourne le total des dépenses pour chaque catégorie."""
    resultats = defaultdict(int)

    for depense in groupe.depenses:
        categorie = depense.categorie
        resultats[categorie] += depense.montant_millimes

    return dict(resultats)


def calculer_pourcentage_categories(groupe):
    """Retourne le pourcentage de chaque catégorie."""
    totaux = calculer_depenses_par_categorie(groupe)
    total = calculer_total_depenses(groupe)

    if total == 0:
        return {}

    pourcentages = {}

    for categorie, montant in totaux.items():
        pourcentages[categorie] = round(
            montant / total * 100, 2
        )

    return pourcentages


def calculer_depenses_par_mois(groupe):
    """Retourne le total des dépenses pour chaque mois."""
    resultats = defaultdict(int)

    for depense in groupe.depenses:
        mois = depense.date.strftime("%Y-%m")
        resultats[mois] += depense.montant_millimes

    return dict(sorted(resultats.items()))


def calculer_nombre_depenses(groupe):
    """Retourne le nombre total de dépenses."""
    return len(groupe.depenses)


def calculer_moyenne_depenses(groupe):
    """Retourne la moyenne des dépenses en millimes."""
    total = calculer_total_depenses(groupe)
    nombre = calculer_nombre_depenses(groupe)

    if nombre == 0:
        return 0

    return total // nombre
