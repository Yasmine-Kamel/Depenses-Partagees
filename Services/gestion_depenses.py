
from datetime import datetime, date
from decimal import Decimal, InvalidOperation
from Models.depence import Depense


def convertir_montant(montant):
    #Convertit un montant en TND vers des millimes entiers.
    try:
        valeur = Decimal(str(montant))
    except (InvalidOperation, ValueError):
        raise ValueError("Montant invalide.")
    if not valeur.is_finite() or valeur <= 0:
        raise ValueError("Le montant doit être strictement positif.")
    millimes = valeur * 1000
    if millimes != millimes.to_integral_value():
        raise ValueError("Le montant ne doit pas dépasser 3 décimales.")
    return int(millimes)


def valider_date(date_depense):
    #Vérifie et convertit la date au format YYYY-MM-DD.
    if isinstance(date_depense, datetime):
        return date_depense.date()
    if isinstance(date_depense, date):
        return date_depense
    try:
        return datetime.strptime( date_depense, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        raise ValueError("Date invalide. Format attendu : YYYY-MM-DD.")

def rechercher_depense(groupe, depense_id):
    #Recherche une dépense par son identifiant
    for depense in groupe.depenses:
        if depense.id == depense_id:
            return depense
    return None


def ajouter_depense(
    groupe,
    date_depense,
    montant,
    payeur_id,
    beneficiaires_ids,
    categorie,
    description=""
):
    # Vérifier la date
    date_validee = valider_date(date_depense)
    # Vérifier le montant
    montant_millimes = convertir_montant(montant)
    # Vérifier le payeur
    membre_ids = {m.id for m in groupe.membres}
    if payeur_id not in membre_ids:
        raise ValueError("Le payeur n'appartient pas au groupe.")
    # Vérifier les bénéficiaires
    if not isinstance(beneficiaires_ids, (list, tuple)):
        raise ValueError("Les bénéficiaires doivent être une liste.")
    beneficiaires_ids = list(beneficiaires_ids)
    if not beneficiaires_ids:
        raise ValueError("Il faut au moins un bénéficiaire.")
    if len(set(beneficiaires_ids)) != len(beneficiaires_ids):
        raise ValueError("Un bénéficiaire ne peut apparaître deux fois.")
    for membre_id in beneficiaires_ids:
        if membre_id not in membre_ids:
            raise ValueError(f"Le membre {membre_id} n'appartient pas au groupe.")

    # Vérifier la catégorie
    if not isinstance(categorie, str) or not categorie.strip():
        raise ValueError("La catégorie est obligatoire.")
    # Générer un identifiant unique
    if groupe.depenses:
        nouvel_id = max(d.id for d in groupe.depenses) + 1
    else:
        nouvel_id = 1
    # Créer la dépense
    nouvelle_depense = Depense(
        nouvel_id,
        date_validee,
        montant_millimes,
        payeur_id,
        beneficiaires_ids,
        categorie.strip(),
        description.strip(),
        reglee=False
    )
    groupe.depenses.append(nouvelle_depense)
    return nouvelle_depense


def modifier_depense(groupe, depense_id, **modifications):#utilise (Kwargs) des arguments nommés pour les modifications
    depense = rechercher_depense(groupe, depense_id)
    if depense is None:
        raise ValueError("Dépense introuvable.")
    champs = {
        "date_depense",
        "montant",
        "payeur_id",
        "beneficiaires_ids",
        "categorie",
        "description",
        "reglee"
    }
    champs_invalides = set(modifications) - champs
    if champs_invalides:
        raise ValueError(
            f"Champs non autorisés : {champs_invalides}"
        )
    # Préparer les nouvelles valeurs sans modifier l'objet avant que toutes les validations soient terminées.
    nouvelle_date = depense.date
    nouveau_montant = depense.montant_millimes
    nouveau_payeur = depense.payeur_id
    nouveaux_beneficiaires = depense.beneficiaires_ids
    nouvelle_categorie = depense.categorie
    nouvelle_description = depense.description
    nouvelle_reglee = depense.reglee
    if "date_depense" in modifications:
        nouvelle_date = valider_date(
            modifications["date_depense"]
        )
    if "montant" in modifications:
        nouveau_montant = convertir_montant(
            modifications["montant"]
        )
    membre_ids = {m.id for m in groupe.membres}
    if "payeur_id" in modifications:
        nouveau_payeur = modifications["payeur_id"]
    if nouveau_payeur not in membre_ids:
        raise ValueError("Le payeur n'appartient pas au groupe.")
    if "beneficiaires_ids" in modifications:
        nouveaux_beneficiaires = modifications["beneficiaires_ids"]
    if not isinstance(nouveaux_beneficiaires, (list, tuple)):
        raise ValueError("Les bénéficiaires doivent être une liste.")
    
    nouveaux_beneficiaires = list(nouveaux_beneficiaires)

    if not nouveaux_beneficiaires:
        raise ValueError("Il faut au moins un bénéficiaire.")
    if len(set(nouveaux_beneficiaires)) != len(nouveaux_beneficiaires):
        raise ValueError("Un bénéficiaire ne peut apparaître deux fois.")
    for membre_id in nouveaux_beneficiaires:
        if membre_id not in membre_ids:
            raise ValueError( f"Le membre {membre_id} n'appartient pas au groupe.")

    if "categorie" in modifications:
        nouvelle_categorie = modifications["categorie"]
    if "reglee" in modifications:
        nouvelle_reglee = modifications["reglee"]

    if not isinstance(nouvelle_reglee, bool):
        raise ValueError("Statut de règlement invalide.")
    
    if not isinstance(nouvelle_categorie, str) or not nouvelle_categorie.strip():
        raise ValueError("La catégorie est obligatoire.")
    if "description" in modifications:
        nouvelle_description = modifications["description"]
    if not isinstance(nouvelle_description, str):
        raise ValueError("La description doit être un texte.")
    # Appliquer les modifications après validation
    depense.date = nouvelle_date
    depense.montant_millimes = nouveau_montant
    depense.payeur_id = nouveau_payeur
    depense.beneficiaires_ids = nouveaux_beneficiaires
    depense.categorie = nouvelle_categorie.strip()
    depense.description = nouvelle_description.strip()
    depense.reglee = nouvelle_reglee
    return depense


def supprimer_depense(groupe, depense_id):
    depense = rechercher_depense(groupe, depense_id)
    if depense is None:
        raise ValueError("Dépense introuvable.")
    groupe.depenses.remove(depense)
    return depense


def lister_depenses(groupe):
    return groupe.depenses


def trier_depenses(groupe, critere="date", ordre="croissant"):
    if critere not in ("date", "montant"):
        raise ValueError("Critère invalide : date ou montant.")
    if ordre not in ("croissant", "decroissant"):
        raise ValueError("Ordre invalide.")
    if critere == "date":
        cle = lambda d: d.date
    else:
        cle = lambda d: d.montant_millimes
    return sorted(
        groupe.depenses,
        key=cle,
        reverse=(ordre == "decroissant")
    )
