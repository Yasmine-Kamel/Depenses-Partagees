
# ============================================
# EXPORTATION.PY
# Exportation du bilan des reglements
# ============================================

import csv
from Services.calcul_soldes import calculer_soldes


def generer_bilan_reglements(groupe):
    """
    Génère une liste de virements en réduisant
    le nombre de transactions nécessaires.
    Les montants sont exprimés en millimes.
    """

    soldes = calculer_soldes(groupe)

    crediteurs = []
    debiteurs = []

    for membre in groupe.membres:
        solde = soldes[membre.id]

        if solde > 0:
            crediteurs.append({
                "id": membre.id,
                "nom": membre.nom,
                "montant": solde
            })

        elif solde < 0:
            debiteurs.append({
                "id": membre.id,
                "nom": membre.nom,
                "montant": -solde
            })

    virements = []

    i = 0
    j = 0

    while i < len(debiteurs) and j < len(crediteurs):

        montant = min(
            debiteurs[i]["montant"],
            crediteurs[j]["montant"]
        )

        virements.append({
            "debiteur": debiteurs[i]["nom"],
            "crediteur": crediteurs[j]["nom"],
            "montant": montant
        })

        debiteurs[i]["montant"] -= montant
        crediteurs[j]["montant"] -= montant

        if debiteurs[i]["montant"] == 0:
            i += 1

        if crediteurs[j]["montant"] == 0:
            j += 1

    return virements


def exporter_bilan_csv(groupe, chemin="Exports/bilan.csv"):
    """
    Exporte le bilan des règlements dans un fichier CSV.
    """

    virements = generer_bilan_reglements(groupe)

    with open(chemin, "w", newline="", encoding="utf-8-sig") as fichier:

        writer = csv.writer(fichier)

        writer.writerow(["Debiteur", "Crediteur", "Montant (TND)"])

        for virement in virements:
            writer.writerow([
                virement["debiteur"],
                virement["crediteur"],
                f'{virement["montant"] / 1000:.3f}'
            ])

    print(f"Bilan CSV exporté avec succès : {chemin}")


def exporter_bilan_txt(groupe, chemin="Exports/bilan.txt"):
    """
    Exporte le bilan des règlements dans un fichier TXT.
    """

    virements = generer_bilan_reglements(groupe)

    with open(chemin, "w", encoding="utf-8") as fichier:

        fichier.write("========== BILAN DES REGLEMENTS ==========\n\n")

        if not virements:
            fichier.write("Aucun virement nécessaire.\n")

        for virement in virements:
            fichier.write(
                f'{virement["debiteur"]} doit payer '
                f'{virement["crediteur"]} : '
                f'{virement["montant"] / 1000:.3f} TND\n'
            )

    print(f"Bilan TXT exporté avec succès : {chemin}")
