from datetime import datetime, date

def creer_filtre_categorie(categorie):
    if not isinstance(categorie, str) or not categorie.strip():
        raise ValueError("La catégorie ne peut pas être vide.")
    categorie = categorie.strip().casefold()
    def filtre(depense):
        return depense.categorie.casefold() == categorie.casefold()
    return filtre

def creer_filtre_membre(membre_id):
    if membre_id is None:
        raise ValueError("L'identifiant du membre est obligatoire.")
    def filtre(depense):
        return (
            depense.payeur_id == membre_id
            or membre_id in depense.beneficiaires_ids
        )
    return filtre

def convertir_date(value):
    if isinstance(value, date):
        return value 
    if isinstance(value, datetime):
        return value.date()
    try:
        return datetime.strptime(value , "%Y-%m-%d").date()
    except (ValueError, TypeError):
        raise ValueError("Date invalide. Format attendu : YYYY-MM-DD.")
        
def creer_filtre_periode(date_debut, date_fin):
    debut = convertir_date(date_debut)
    fin = convertir_date(date_fin)
    if debut > fin:
        raise ValueError("La date de début doit être antérieure à la date de fin.")
    def filtre(depense):
        date_depense = convertir_date(depense.date)
        return debut <= depense.date <= fin
    return filtre

def filtrer_depenses(groupe, filtre):
    if not callable(filtre):
        raise TypeError("Le filtre doit être une fonction.")
    return list(filter(filtre, groupe.depenses))


''' 
Pour utiliser les fonctions de filtres :
    filtre = creer_filtre_categorie("Transport")
    resultat = filtrer_depenses(groupe, filtre)

'''
