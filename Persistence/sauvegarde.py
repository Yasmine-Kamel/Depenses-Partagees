
# ============================================
# SAUVEGARDE.PY
# Sauvegarde et chargement des groupes
# ============================================

import json
import os

from Models.groupe import Groupe
from Models.membre import Membre
from Models.depence import Depense
from datetime import date


# ============================================
# 1. SAUVEGARDER UN GROUPE
# ============================================

def sauvegarder_groupe(groupe, chemin="Data/groupe.json"):
    """
    Sauvegarde les informations d'un groupe dans un fichier JSON.
    """

    donnees = {
        "nom": groupe.nom,

        "membres": [
            {
                "id": membre.id,
                "nom": membre.nom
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
                "description": depense.description
            }
            for depense in groupe.depenses
        ]
    }

    # Créer le dossier si nécessaire
    os.makedirs(os.path.dirname(chemin), exist_ok=True)

    # Écrire les données dans le fichier JSON
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=4, ensure_ascii=False)

    print(f"Groupe sauvegardé avec succès dans : {chemin}")


# ============================================
# 2. CHARGER UN GROUPE
# ============================================

def charger_groupe(chemin="Data/groupe.json"):
    """
    Charge les informations d'un groupe depuis un fichier JSON.
    """

    if not os.path.exists(chemin):
        raise FileNotFoundError(
            f"Le fichier {chemin} n'existe pas."
        )

    with open(chemin, "r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)

    # Recréer le groupe
    groupe = Groupe(donnees["nom"])

    # Recréer les membres
    for membre_data in donnees["membres"]:
        membre = Membre(
            membre_data["id"],
            membre_data["nom"]
        )

        groupe.membres.append(membre)

    # Recréer les dépenses
    for depense_data in donnees["depenses"]:
        depense = Depense(
            depense_data["id"],
            date.fromisoformat(depense_data["date"]),
            depense_data["montant_millimes"],
            depense_data["payeur_id"],
            depense_data["beneficiaires_ids"],
            depense_data["categorie"],
            depense_data["description"]
        )

        groupe.depenses.append(depense)

    print(f"Groupe chargé avec succès depuis : {chemin}")

    return groupe
