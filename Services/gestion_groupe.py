from Models.groupe import Groupe

def creer_groupe(nom):
    if not isinstance(nom, str) or not nom.strip():
        raise ValueError("Le nom du groupe ne peut pas être vide.")
    nom = nom.strip()
    if len(nom) > 100:
        raise ValueError(
            "Le nom du groupe ne doit pas dépasser 100 caractères."
        )
    return Groupe(nom)