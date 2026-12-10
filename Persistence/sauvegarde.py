
# Persistence/sauvegarde.py

import json
from pathlib import Path
from datetime import date

from Models.groupe import Groupe
from Models.membre import Membre
from Models.depence import Depense

# Chemin absolu vers le dossier principal du projet
ROOT_DIR = Path(__file__).resolve().parent.parent

# Fichier utilisé pour sauvegarder le groupe
CHEMIN_DEFAUT = ROOT_DIR / "Data" / "groupe.json"

# ============================================
# 1. SAUVEGARDER UN GROUPE
# ============================================

def sauvegarder_groupe(groupe, chemin=None):
    """
    Sauvegarde un groupe, ses membres et ses dépenses
    dans un fichier JSON.
    """
    if chemin is None:
        chemin = CHEMIN_DEFAUT
    else:
        chemin = Path(chemin)

    donnees = {
        "nom": groupe.nom,

        "membres": [
            {
                "id": membre.id,
                "nom": membre.nom,
            }
            for membre in groupe.membres
        ],

        "depenses": [
            {
                "id": depense.id,
                "date": depense.date.isoformat(),
                "montant_millimes": depense.montant_millimes,
                "payeur_id": depense.payeur_id,
                "beneficiaires_ids": depense.beneficiaires_ids,
                "categorie": depense.categorie,
                "description": depense.description,
                "reglee": depense.reglee
            }
            for depense in groupe.depenses
        ]
    }

    # Créer automatiquement le dossier parent s'il n'existe pas
    chemin.parent.mkdir(parents=True, exist_ok=True)

    # Écrire les données dans le fichier JSON
    with chemin.open("w", encoding="utf-8") as fichier:
        json.dump(
            donnees,
            fichier,
            indent=4,
            ensure_ascii=False
        )


# ============================================
# 2. CHARGER UN GROUPE
# ============================================

def charger_groupe(chemin=None):
    """
    Charge un groupe depuis un fichier JSON.

    Reconstitue :
    - L'objet Groupe
    - La liste des membres
    - La liste des dépenses

    Retourne un objet Groupe.
    Déclenche FileNotFoundError si le fichier n'existe pas.
    """

    if chemin is None:
        chemin = CHEMIN_DEFAUT
    else:
        chemin = Path(chemin)

    if not chemin.exists():
        raise FileNotFoundError(
            f"Le fichier {chemin} n'existe pas."
        )

    # Lire les données JSON
    with chemin.open("r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)

    # Recréer le groupe
    groupe = Groupe(donnees["nom"])

    # Recréer les membres
    for membre_data in donnees.get("membres", []):

        membre = Membre(
        membre_data["id"],
        membre_data["nom"],
    )
        groupe.membres.append(membre)

    # Recréer les dépenses
    for depense_data in donnees.get("depenses", []):

        depense = Depense(
        depense_data["id"],
        date.fromisoformat(depense_data["date"]),
        depense_data["montant_millimes"],
        depense_data["payeur_id"],
        depense_data["beneficiaires_ids"],
        depense_data["categorie"],
        depense_data["description"],
        depense_data.get("reglee", False)
    )
        groupe.depenses.append(depense)

    return groupe
