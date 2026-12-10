def calculer_soldes(groupe):
    """
    Calcule le solde de chaque membre du groupe.
    Solde = total payé - total dû
    - Les montants sont exprimés en millimes.
    - Un solde positif signifie que le membre doit recevoir.
    - Un solde négatif signifie qu'il doit payer.

    En cas de division non exacte, le reste est attribué au premier bénéficiaire de la liste  """
    soldes = {membre.id: 0 for membre in groupe.membres}
    for depense in groupe.depenses:
        if depense.reglee:
            continue
        montant = depense.montant_millimes
        payeur_id = depense.payeur_id
        beneficiaires = depense.beneficiaires_ids
        
        if payeur_id not in soldes:
            raise ValueError(f"Le payeur avec l'identifiant {payeur_id} n'existe pas dans le groupe.")
        
        if not beneficiaires:
            raise ValueError(f"La dépense {depense.id} ne possède aucun bénéficiaire.")
        
        if len(set(beneficiaires)) != len(beneficiaires):
            raise ValueError(f"Bénéficiaires dupliqués dans la dépense {depense.id}.")
        
        for membre_id in beneficiaires:
            if membre_id not in soldes:
                raise ValueError(f"Le bénéficiaire avec l'identifiant {membre_id} est inconnu dans le groupe.")
        
        soldes[payeur_id] += montant
        part = montant // len(beneficiaires)
        reste = montant % len(beneficiaires)
        
        for i, membre_id in enumerate(beneficiaires):
            part_membre = part
            if i == 0:
                part_membre += reste
            soldes[membre_id] -= part_membre
    
    return soldes

def verifier_soldes(soldes):
    """
    Vérifie que les soldes sont valides et que leur somme
    est égale à zéro avec une tolérance de 10 millimes.
    Exceptions :
        TypeError si les données ne sont pas valides.
        ValueError si la somme dépasse la tolérance.
    """
    # Vérifier que soldes est un dictionnaire
    if not isinstance(soldes, dict):
        raise TypeError("Les soldes doivent être fournis sous forme de dictionnaire.")

    # Vérifier les montants
    for membre_id, solde in soldes.items():

        if membre_id is None:
            raise ValueError("L'identifiant d'un membre ne peut pas être nul.")

        if isinstance(solde, bool) or not isinstance(solde, int):
            raise TypeError(
                f"Le solde du membre {membre_id} doit être un entier en millimes."
            )

    # Calculer la somme des soldes
    total = sum(soldes.values())
    # Tolérance : 0.01 TND = 10 millimes
    tolerance = 10
    if abs(total) > tolerance:
        raise ValueError(
            f"Les soldes ne sont pas équilibrés. "
            f"Somme obtenue : {total} millimes."
        )

    return True

def afficher_soldes(groupe, soldes):
    print("\n========== SOLDES DU GROUPE ==========")

    #Affiche les soldes de chaque membre du groupe.
    for membre in groupe.membres:
        solde = soldes.get(membre.id, 0)
        montant = solde / 1000
        if solde > 0:
            print(f"{membre.nom} doit recevoir {montant:.3f} unités.")
        elif solde < 0:
            print(f"{membre.nom} doit payer {-montant:.3f} unités.")
        else:
            print(f"{membre.nom} : Aucun montant à payer ou recevoir.")
