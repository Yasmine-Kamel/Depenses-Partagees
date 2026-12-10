class Depense:
    def __init__(
        self,
        id,
        date,
        montant_millimes,
        payeur_id,
        beneficiaires_ids,
        categorie,
        description,
        reglee=False
    ):
        self.id = id
        self.date = date
        self.montant_millimes = montant_millimes
        self.payeur_id = payeur_id
        self.beneficiaires_ids = beneficiaires_ids
        self.categorie = categorie
        self.description = description
        self.reglee = reglee
"""
    reglee = False : dépense non réglée.
    reglee = True : dépense réglée et par defaut n'est pas réglée.
"""