
def regler(soldes):
    """
    Calcule les virements nécessaires pour équilibrer les soldes.

    Principe :
    - Les soldes négatifs représentent les débiteurs.
    - Les soldes positifs représentent les créditeurs.
    - On trie les débiteurs et les créditeurs par montant décroissant.
    - On associe à chaque étape le plus grand débiteur
      au plus grand créditeur.
    - Le montant du virement est le minimum entre la dette
      et la créance.

    Paramètre :
        soldes : dictionnaire {membre_id: solde_millimes}

    Retour :
        Liste de dictionnaires contenant :
        - debiteur_id
        - crediteur_id
        - montant
    """

    # 1. Vérifier les données
    if not isinstance(soldes, dict):
        raise TypeError("Les soldes doivent être un dictionnaire.")

    for membre_id, solde in soldes.items():

        if membre_id is None:
            raise ValueError("L'identifiant d'un membre ne peut pas être nul.")

        if isinstance(solde, bool) or not isinstance(solde, int):
            raise TypeError(
                f"Le solde du membre {membre_id} doit être un entier en millimes."
            )

    # 2. Vérifier que la somme est exactement nulle
    # La tolérance de verifier_soldes ne suffit pas pour
    # garantir un règlement complet.
    if sum(soldes.values()) != 0:
        raise ValueError(
            "Impossible de régler les soldes : leur somme doit être exactement égale à zéro."
        )

    # 3. Séparer les débiteurs et les créditeurs
    debiteurs = []
    crediteurs = []

    for membre_id, solde in soldes.items():

        if solde < 0:
            debiteurs.append([membre_id, -solde])

        elif solde > 0:
            crediteurs.append([membre_id, solde])

    # 4. Trier par montant décroissant
    debiteurs.sort(key=lambda x: x[1], reverse=True)
    crediteurs.sort(key=lambda x: x[1], reverse=True)

    # 5. Calculer les virements
    virements = []

    i = 0
    j = 0

    while i < len(debiteurs) and j < len(crediteurs):

        debiteur_id, dette = debiteurs[i]
        crediteur_id, creance = crediteurs[j]

        # Le virement correspond au minimum entre la dette
        # et la créance.
        montant = min(dette, creance)

        virements.append({
            "debiteur_id": debiteur_id,
            "crediteur_id": crediteur_id,
            "montant": montant
        })
        # Mettre à jour les montants restants
        debiteurs[i][1] -= montant
        crediteurs[j][1] -= montant
        # Passer au débiteur suivant si sa dette est réglée
        if debiteurs[i][1] == 0:
            i += 1
        # Passer au créditeur suivant si sa créance est réglée
        if crediteurs[j][1] == 0:
            j += 1

    # 6. Vérifier que tous les montants ont été réglés
    if i != len(debiteurs) or j != len(crediteurs):
        raise ValueError("Le règlement des soldes est incomplet.")

    # 7. Vérifier le nombre maximal de virements
    if len(virements) > len(soldes) - 1:
        raise ValueError(
            "Le nombre de virements dépasse la limite autorisée."
        )

    return virements


def afficher_reglements(groupe, virements):
    """
    Affiche les virements en utilisant les noms des membres.
    Les montants sont stockés en millimes et affichés en TND.
    """
    if not virements:
        print("Aucun remboursement nécessaire.")
        return
    # Créer un dictionnaire pour retrouver les noms
    membres = {
        membre.id: membre.nom
        for membre in groupe.membres
    }
    for virement in virements:
        debiteur = membres[virement["debiteur_id"]]
        crediteur = membres[virement["crediteur_id"]]

        montant = virement["montant"] / 1000

        print(
            f"{debiteur} doit verser {montant:.3f} TND à {crediteur}."
        )
