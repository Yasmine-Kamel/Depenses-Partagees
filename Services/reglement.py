
def regler(soldes):
    """
    Détermine les virements nécessaires pour équilibrer les soldes du groupe.
    Paramètre :
        soldes : dictionnaire {membre_id: solde_en_millimes}
    Retour :
        Liste de dictionnaires contenant :
        - debiteur_id
        - crediteur_id
        - montant (en millimes)
    Algorithme :
        À chaque étape, on apparie le plus grand débiteur au plus grand créditeur.
    """
    debiteurs = []
    crediteurs = []
    for membre_id, solde in soldes.items():

        if solde < 0:
            debiteurs.append([membre_id, -solde])

        elif solde > 0:
            crediteurs.append([membre_id, solde])
    # Trier les listes par montant décroissant
    debiteurs.sort(key=lambda x: x[1], reverse=True)
    crediteurs.sort(key=lambda x: x[1], reverse=True)
    virements = []
    i = 0  # Indice du débiteur
    j = 0  # Indice du créditeur

    # Apparier les débiteurs et les créditeurs
    while i < len(debiteurs) and j < len(crediteurs):
        debiteur_id, dette = debiteurs[i]
        crediteur_id, creance = crediteurs[j]
        # Calculer le montant du virement
        montant = min(dette, creance)
        # Enregistrer le virement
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
