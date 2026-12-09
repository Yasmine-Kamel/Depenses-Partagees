
# ============================================
# MAIN.PY - TEST GLOBAL DU PROJET
# Dépenses partagées
# ============================================

from Models.groupe import Groupe

from Services.gestion_membres import (
    ajouter_membre,
    lister_membres
)

from Services.gestion_depenses import (
    ajouter_depense,
    modifier_depense,
    supprimer_depense,
    lister_depenses,
    trier_depenses
)

from Services.filtres import (
    creer_filtre_categorie,
    creer_filtre_membre,
    creer_filtre_periode,
    filtrer_depenses
)

from Services.calcul_soldes import (
    calculer_soldes,
    verifier_soldes,
    afficher_soldes
)

from Analytics.statistiques import (
    calculer_total_depenses,
    calculer_depenses_par_membre,
    calculer_depenses_par_categorie,
    calculer_pourcentage_categories,
    calculer_depenses_par_mois,
    calculer_moyenne_depenses
)

from Analytics.graphiques import afficher_tous_les_graphiques

from Exports.exportation import (
    exporter_bilan_csv,
    exporter_bilan_txt
)
from Persistence.sauvegarde import (
    sauvegarder_groupe,
    charger_groupe
)


# ============================================
# FONCTIONS D'AFFICHAGE
# ============================================

def afficher_titre(titre):
    print("\n" + "=" * 50)
    print(titre)
    print("=" * 50)


def afficher_membres(groupe):
    afficher_titre("LISTE DES MEMBRES")

    for membre in lister_membres(groupe):
        print(f"ID : {membre.id} | Nom : {membre.nom}")


def afficher_depenses(depenses):
    if not depenses:
        print("Aucune dépense trouvée.")
        return

    for depense in depenses:
        print(
            f"ID : {depense.id} | "
            f"Date : {depense.date} | "
            f"Description : {depense.description} | "
            f"Montant : {depense.montant_millimes / 1000:.3f} TND | "
            f"Catégorie : {depense.categorie}"
        )


# ============================================
# PROGRAMME PRINCIPAL
# ============================================

def main():

    # ========================================
    # 1. CREATION DU GROUPE
    # ========================================

    afficher_titre("CREATION DU GROUPE")

    groupe = Groupe("Voyage")

    ali = ajouter_membre(groupe, "Ali")
    sara = ajouter_membre(groupe, "Sara")
    omar = ajouter_membre(groupe, "Omar")

    afficher_membres(groupe)


    # ========================================
    # 2. AJOUT DES DEPENSES
    # ========================================

    afficher_titre("AJOUT DES DEPENSES")

    d1 = ajouter_depense(
        groupe,
        "2026-12-02",
        90,
        ali.id,
        [ali.id, sara.id, omar.id],
        "Transport",
        "Taxi"
    )

    d2 = ajouter_depense(
        groupe,
        "2026-12-05",
        60,
        sara.id,
        [ali.id, sara.id],
        "Restaurant",
        "Déjeuner"
    )

    d3 = ajouter_depense(
        groupe,
        "2026-12-10",
        120,
        omar.id,
        [ali.id, omar.id],
        "Transport",
        "Train"
    )

    afficher_depenses(lister_depenses(groupe))


    # ========================================
    # 3. MODIFICATION D'UNE DEPENSE
    # ========================================

    afficher_titre("MODIFICATION D'UNE DEPENSE")

    modifier_depense(
        groupe,
        d1.id,
        description="Taxi - trajet aéroport"
    )

    print("Dépense modifiée avec succès.")

    afficher_depenses(lister_depenses(groupe))


    # ========================================
    # 4. SUPPRESSION D'UNE DEPENSE
    # ========================================

    afficher_titre("SUPPRESSION D'UNE DEPENSE")

    # Création d'une dépense temporaire
    depense_temp = ajouter_depense(
        groupe,
        "2026-12-11",
        10,
        ali.id,
        [ali.id, sara.id],
        "Autre",
        "Dépense temporaire"
    )

    # Suppression de la dépense temporaire
    supprimer_depense(groupe, depense_temp.id)

    print("Dépense temporaire supprimée avec succès.")

    afficher_depenses(lister_depenses(groupe))


    # ========================================
    # 5. TRI DES DEPENSES PAR DATE
    # ========================================

    afficher_titre("TRI DES DEPENSES PAR DATE")

    depenses_triees = trier_depenses(
        groupe,
        critere="date",
        ordre="croissant"
    )

    afficher_depenses(depenses_triees)


    # ========================================
    # 6. FILTRAGE PAR CATEGORIE
    # ========================================

    afficher_titre("FILTRAGE PAR CATEGORIE : TRANSPORT")

    filtre = creer_filtre_categorie("Transport")

    resultats = filtrer_depenses(groupe, filtre)

    afficher_depenses(resultats)


    # ========================================
    # 7. FILTRAGE PAR MEMBRE
    # ========================================

    afficher_titre("DEPENSES CONCERNEES PAR ALI")

    filtre = creer_filtre_membre(ali.id)

    resultats = filtrer_depenses(groupe, filtre)

    afficher_depenses(resultats)


    # ========================================
    # 8. FILTRAGE PAR PERIODE
    # ========================================

    afficher_titre("DEPENSES DU 1 AU 7 DECEMBRE")

    filtre = creer_filtre_periode(
        "2026-12-01",
        "2026-12-07"
    )

    resultats = filtrer_depenses(groupe, filtre)

    afficher_depenses(resultats)


    # ========================================
    # 9. CALCUL DES SOLDES
    # ========================================

    afficher_titre("CALCUL DES SOLDES")

    soldes = calculer_soldes(groupe)

    afficher_soldes(groupe, soldes)


    # ========================================
    # 10. VERIFICATION DES SOLDES
    # ========================================

    afficher_titre("VERIFICATION DES SOLDES")

    if verifier_soldes(soldes):
        print("Les soldes sont corrects.")
        print("La somme des soldes est égale à zéro.")
    else:
        print("Erreur : les soldes ne sont pas équilibrés.")


    # ========================================
    # 11. STATISTIQUES GENERALES
    # ========================================

    afficher_titre("STATISTIQUES GENERALES")

    total = calculer_total_depenses(groupe)

    print(f"Total des dépenses : {total / 1000:.3f} TND")

    print(f"Nombre de dépenses : {len(lister_depenses(groupe))}")

    print("\nDépenses par membre :")
    print(calculer_depenses_par_membre(groupe))

    print("\nDépenses par catégorie :")
    print(calculer_depenses_par_categorie(groupe))

    print("\nPourcentage par catégorie :")
    print(calculer_pourcentage_categories(groupe))

    print("\nDépenses par mois :")
    print(calculer_depenses_par_mois(groupe))

    moyenne = calculer_moyenne_depenses(groupe)

    print(f"\nMoyenne des dépenses : {moyenne / 1000:.3f} TND")


    # ========================================
    # 12. GRAPHIQUES
    # ========================================

    afficher_titre("VISUALISATION GRAPHIQUE")

    afficher_tous_les_graphiques(groupe)

    # ========================================
    # 13. EXPORTATION DU BILAN
    # ========================================

    afficher_titre("EXPORTATION DU BILAN")

    exporter_bilan_csv(groupe)
    exporter_bilan_txt(groupe)

    # ========================================
    # 14. SAUVEGARDE DU GROUPE
    # ========================================

    afficher_titre("SAUVEGARDE DU GROUPE")

    sauvegarder_groupe(groupe)


    # ========================================
    # FIN DU TEST GLOBAL
    # ========================================

    afficher_titre("FIN DU TEST GLOBAL")

    print("Tous les tests ont été exécutés.")


# ============================================
# POINT D'ENTREE DU PROGRAMME
# ============================================

if __name__ == "__main__":
    main()
