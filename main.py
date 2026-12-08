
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


def afficher_titre(titre):
    print("\n" + "=" * 50)
    print(titre)
    print("=" * 50)


def afficher_membres(groupe):
    afficher_titre("LISTE DES MEMBRES")

    for membre in lister_membres(groupe):
        print(f"ID : {membre.id} | Nom : {membre.nom}")


def afficher_depenses(depenses):
    for depense in depenses:
        print(
            f"ID : {depense.id} | "
            f"Date : {depense.date} | "
            f"Description : {depense.description} | "
            f"Montant : {depense.montant_millimes / 1000:.3f} TND | "
            f"Catégorie : {depense.categorie}"
        )


def main():
    groupe = Groupe("Voyage")
    ali = ajouter_membre(groupe, "Ali")
    sara = ajouter_membre(groupe, "Sara")
    omar = ajouter_membre(groupe, "Omar")

    afficher_membres(groupe)
    # ========================================
    # 3. AJOUT DES DEPENSES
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

    afficher_titre("MODIFICATION D'UNE DEPENSE")

    modifier_depense(
        groupe,
        d1.id,
        description="Taxi - trajet aéroport"
    )

    print("Dépense modifiée avec succès.")

    afficher_depenses(lister_depenses(groupe))


    # ========================================
    # 5. SUPPRESSION D'UNE DEPENSE
    # ========================================

    afficher_titre("TEST DE SUPPRESSION D'UNE DEPENSE")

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

    # Suppression de cette dépense
    supprimer_depense(groupe, depense_temp.id)

    print("Dépense temporaire supprimée avec succès.")

    # Les trois dépenses principales sont conservées
    afficher_depenses(lister_depenses(groupe))


    # ========================================
    # 6. TRI DES DEPENSES
    # ========================================

    afficher_titre("TRI DES DEPENSES PAR DATE")

    depenses_triees = trier_depenses(
        groupe,
        critere="date",
        ordre="croissant"
    )

    afficher_depenses(depenses_triees)


    # ========================================
    # 7. FILTRAGE PAR CATEGORIE
    # ========================================

    afficher_titre("FILTRAGE PAR CATEGORIE : TRANSPORT")

    filtre = creer_filtre_categorie("Transport")

    resultats = filtrer_depenses(groupe, filtre)

    afficher_depenses(resultats)


    # ========================================
    # 8. FILTRAGE PAR MEMBRE
    # ========================================

    afficher_titre("DEPENSES CONCERNEES PAR ALI")

    filtre = creer_filtre_membre(ali.id)

    resultats = filtrer_depenses(groupe, filtre)

    afficher_depenses(resultats)


    # ========================================
    # 9. FILTRAGE PAR PERIODE
    # ========================================

    afficher_titre("DEPENSES DU 1 AU 7 DECEMBRE")

    filtre = creer_filtre_periode(
        "2026-12-01",
        "2026-12-07"
    )

    resultats = filtrer_depenses(groupe, filtre)

    afficher_depenses(resultats)


    # ========================================
    # 10. CALCUL DES SOLDES
    # ========================================

    afficher_titre("CALCUL DES SOLDES")

    soldes = calculer_soldes(groupe)

    afficher_soldes(groupe, soldes)


    # ========================================
    # 11. VERIFICATION DES SOLDES
    # ========================================

    afficher_titre("VERIFICATION DES SOLDES")

    if verifier_soldes(soldes):
        print("Les soldes sont corrects.")
        print("La somme des soldes est égale à zéro.")

    print("\nTEST GLOBAL TERMINE AVEC SUCCES.")


# ============================================
# POINT D'ENTREE DU PROGRAMME
# ============================================

if __name__ == "__main__":
    main()
