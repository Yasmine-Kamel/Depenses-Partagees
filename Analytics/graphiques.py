
import matplotlib.pyplot as plt

from Analytics.statistiques import (
    calculer_total_depenses,
    calculer_depenses_par_membre,
    calculer_depenses_par_categorie,
    calculer_depenses_par_mois,
)


def graphique_depenses_par_membre(groupe):
    """Compare les montants payés et les parts dues par membre."""

    total_paye, total_du = calculer_depenses_par_membre(groupe)

    noms = [membre.nom for membre in groupe.membres]

    payes = [
        total_paye[membre.id] / 1000
        for membre in groupe.membres
    ]

    dus = [
        total_du[membre.id] / 1000
        for membre in groupe.membres
    ]

    positions = range(len(noms))
    largeur = 0.35

    plt.figure(figsize=(9, 5))

    plt.bar(
        [p - largeur / 2 for p in positions],
        payes,
        largeur,
        label="Total payé"
    )

    plt.bar(
        [p + largeur / 2 for p in positions],
        dus,
        largeur,
        label="Part due"
    )

    plt.xticks(list(positions), noms)
    plt.ylabel("Montant (TND)")
    plt.title("Dépenses par membre")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


def graphique_depenses_par_categorie(groupe):
    """Affiche la répartition des dépenses par catégorie."""

    depenses = calculer_depenses_par_categorie(groupe)

    if not depenses:
        print("Aucune dépense à afficher.")
        return

    categories = list(depenses.keys())
    montants = [
        montant / 1000
        for montant in depenses.values()
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(categories, montants)

    plt.xlabel("Catégories")
    plt.ylabel("Montant (TND)")
    plt.title("Dépenses par catégorie")
    plt.xticks(rotation=30)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


def graphique_repartition_categories(groupe):
    """Affiche un diagramme circulaire des catégories."""

    depenses = calculer_depenses_par_categorie(groupe)

    if not depenses:
        print("Aucune dépense à afficher.")
        return

    categories = list(depenses.keys())
    montants = [
        montant / 1000
        for montant in depenses.values()
    ]

    plt.figure(figsize=(7, 7))

    plt.pie(
        montants,
        labels=categories,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Répartition des dépenses")
    plt.axis("equal")
    plt.show()


def graphique_depenses_par_mois(groupe):
    """Affiche l'évolution des dépenses mensuelles."""

    depenses = calculer_depenses_par_mois(groupe)

    if not depenses:
        print("Aucune dépense à afficher.")
        return

    mois = list(depenses.keys())
    montants = [
        montant / 1000
        for montant in depenses.values()
    ]

    plt.figure(figsize=(9, 5))

    plt.plot(
        mois,
        montants,
        marker="o",
        linewidth=2
    )

    plt.xlabel("Mois")
    plt.ylabel("Montant (TND)")
    plt.title("Évolution des dépenses par mois")
    plt.xticks(rotation=30)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


def afficher_tous_les_graphiques(groupe):
    """Affiche tous les graphiques du groupe."""

    if not groupe.depenses:
        print("Aucune dépense disponible.")
        return

    graphique_depenses_par_membre(groupe)
    graphique_depenses_par_categorie(groupe)
    graphique_repartition_categories(groupe)
    graphique_depenses_par_mois(groupe)
