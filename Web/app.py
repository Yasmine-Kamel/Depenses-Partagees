
import sys
from pathlib import Path
from datetime import date


# ============================================
# 1. CONFIGURATION DES CHEMINS
# ============================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


# ============================================
# 2. IMPORTATION DES BIBLIOTHÈQUES
# ============================================

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    send_file
)

from Services.gestion_groupe import creer_groupe

from Services.gestion_membres import (
    ajouter_membre,
    supprimer_membre,
    lister_membres
)

from Services.gestion_depenses import (
    ajouter_depense,
    supprimer_depense,
    lister_depenses
)

from Persistence.sauvegarde import (
    sauvegarder_groupe,
    charger_groupe
)

from Services.filtres import (
    creer_filtre_categorie,
    creer_filtre_membre,
    creer_filtre_periode,
    filtrer_depenses
)

from Services.calcul_soldes import (
    calculer_soldes,
    verifier_soldes
)

from Services.reglement import regler

from Analytics.statistiques import (
    calculer_total_depenses,
    calculer_depenses_par_membre,
    calculer_depenses_par_categorie,
    calculer_pourcentage_categories,
    calculer_depenses_par_mois,
    calculer_nombre_depenses,
    calculer_moyenne_depenses
)

from Analytics.graphiques import afficher_tous_les_graphiques

from Exports.exportation import (
    exporter_bilan_csv,
    exporter_bilan_txt
)

# ============================================
# 3. CONFIGURATION DE FLASK
# ============================================

app = Flask(
    __name__,
    template_folder="vues",
    static_folder="ressources",
    static_url_path="/ressources"
)

app.secret_key = "SplitEase_cle_secrete_2026"


# ============================================
# 4. CHARGEMENT DU GROUPE
# ============================================

try:
    groupe = charger_groupe()
    print("Groupe chargé depuis le fichier JSON.")

except FileNotFoundError:
    groupe = None
    print("Aucun groupe existant. Création nécessaire.")


# ============================================
# 5. VÉRIFICATION DU GROUPE
# ============================================

@app.before_request
def verifier_groupe():

    # Sans groupe, l'utilisateur doit d'abord en créer un.
    if groupe is None:

        routes_autorisees = ["page_groupe", "static"]

        if request.endpoint not in routes_autorisees:
            return redirect(url_for("page_groupe"))


# ============================================
# 6. GESTION DU GROUPE
# ============================================

@app.route("/groupe", methods=["GET", "POST"])
def page_groupe():

    global groupe

    if request.method == "POST":

        nom = request.form.get("nom", "")

        # Si un groupe existe déjà, demander confirmation.
        if groupe is not None:

            confirmation = request.form.get("confirmer_remplacement")

            if confirmation != "oui":

                flash(
                    "Confirme le remplacement du groupe actuel.",
                    "error"
                )

                return redirect(url_for("page_groupe"))

        try:

            nouveau_groupe = creer_groupe(nom)

            # Remplacer le groupe courant.
            groupe = nouveau_groupe

            # Sauvegarder immédiatement le nouveau groupe.
            sauvegarder_groupe(groupe)

            flash(
                f"Le groupe « {groupe.nom} » a été créé avec succès.",
                "success"
            )

            return redirect(url_for("dashboard"))

        except ValueError as e:

            flash(str(e), "error")

        except OSError as e:

            flash(
                f"Erreur lors de la sauvegarde : {e}",
                "error"
            )

    return render_template(
        "groupe.html",
        groupe=groupe
    )


# ============================================
# 7. TABLEAU DE BORD
# ============================================

@app.route("/")
def dashboard():

    nombre_membres = len(groupe.membres)
    nombre_depenses = len(groupe.depenses)

    total_millimes = sum(
        depense.montant_millimes
        for depense in groupe.depenses
    )

    total_depenses = total_millimes / 1000

    montant_moyen = (
        total_depenses / nombre_depenses
        if nombre_depenses > 0
        else 0
    )

    return render_template(
        "dashboard.html",
        groupe=groupe,
        nombre_membres=nombre_membres,
        nombre_depenses=nombre_depenses,
        total_depenses=total_depenses,
        montant_moyen=montant_moyen
    )


# ============================================
# 8. GESTION DES MEMBRES
# ============================================

@app.route("/membres", methods=["GET", "POST"])
def membres():

    if request.method == "POST":

        nom = request.form.get("nom", "")

        try:

            nouveau_membre = ajouter_membre(groupe, nom)

            # Sauvegarder après l'ajout.
            sauvegarder_groupe(groupe)

            flash(
                f"Le membre {nouveau_membre.nom} a été ajouté avec succès.",
                "success"
            )

        except ValueError as e:

            flash(str(e), "error")

        except OSError as e:

            flash(
                f"Erreur lors de la sauvegarde : {e}",
                "error"
            )

        return redirect(url_for("membres"))

    liste_membres = lister_membres(groupe)

    return render_template(
        "membres.html",
        membres=liste_membres
    )


@app.route("/membres/supprimer/<int:membre_id>", methods=["POST"])
def supprimer_membre_route(membre_id):

    try:

        membre = supprimer_membre(groupe, membre_id)

        # Sauvegarder après la suppression.
        sauvegarder_groupe(groupe)

        flash(
            f"Le membre {membre.nom} a été supprimé avec succès.",
            "success"
        )

    except ValueError as e:

        flash(str(e), "error")

    except OSError as e:

        flash(
            f"Erreur lors de la sauvegarde : {e}",
            "error"
        )

    return redirect(url_for("membres"))


# ============================================
# 9. GESTION DES DÉPENSES
# ============================================

@app.route("/depenses", methods=["GET", "POST"])
def depenses():

    if request.method == "POST":

        try:

            date_depense = request.form.get("date")
            montant = request.form.get("montant")

            payeur_id = int(request.form.get("payeur_id"))

            beneficiaires_ids = [
                int(membre_id)
                for membre_id in request.form.getlist("beneficiaires_ids")
            ]

            categorie = request.form.get("categorie")
            description = request.form.get("description", "")

            nouvelle_depense = ajouter_depense(
                groupe,
                date_depense,
                montant,
                payeur_id,
                beneficiaires_ids,
                categorie,
                description
            )

            # Sauvegarder après l'ajout.
            sauvegarder_groupe(groupe)

            flash(
                "La dépense a été ajoutée avec succès.",
                "success"
            )

        except (ValueError, TypeError) as e:

            flash(str(e), "error")

        except OSError as e:

            flash(
                f"Erreur lors de la sauvegarde : {e}",
                "error"
            )

        return redirect(url_for("depenses"))

    return render_template(
        "depenses.html",
        depenses=lister_depenses(groupe),
        membres=lister_membres(groupe),
        today=date.today().isoformat()
    )


@app.route("/depenses/supprimer/<int:depense_id>", methods=["POST"])
def supprimer_depense_route(depense_id):

    try:

        supprimer_depense(groupe, depense_id)

        # Sauvegarder après la suppression.
        sauvegarder_groupe(groupe)

        flash(
            "La dépense a été supprimée avec succès.",
            "success"
        )

    except ValueError as e:

        flash(str(e), "error")

    except OSError as e:

        flash(
            f"Erreur lors de la sauvegarde : {e}",
            "error"
        )

    return redirect(url_for("depenses"))


# ============================================
# 10. FILTRES DES DÉPENSES
# ============================================

@app.route("/filtres")
def filtres():

    categorie = request.args.get("categorie", "")
    membre_id = request.args.get("membre_id", "")
    date_debut = request.args.get("date_debut", "")
    date_fin = request.args.get("date_fin", "")

    filtres_actifs = []

    try:

        # Filtre par catégorie.
        if categorie:

            filtre = creer_filtre_categorie(categorie)
            filtres_actifs.append(filtre)

        # Filtre par membre.
        if membre_id:

            filtre = creer_filtre_membre(int(membre_id))
            filtres_actifs.append(filtre)

        # Filtre par période.
        if date_debut or date_fin:

            if not date_debut or not date_fin:

                raise ValueError(
                    "Veuillez sélectionner les deux dates."
                )

            filtre = creer_filtre_periode(
                date_debut,
                date_fin
            )

            filtres_actifs.append(filtre)

        # Application simultanée des filtres.
        if filtres_actifs:

            def filtre_combine(depense):

                return all(
                    filtre(depense)
                    for filtre in filtres_actifs
                )

            depenses_filtrees = filtrer_depenses(
                groupe,
                filtre_combine
            )

        else:

            # Aucun critère : afficher toutes les dépenses.
            depenses_filtrees = groupe.depenses

    except ValueError as e:

        flash(str(e), "error")
        depenses_filtrees = []

    # Récupération des catégories existantes.
    categories = sorted({
        depense.categorie
        for depense in groupe.depenses
    })

    return render_template(
        "filtres.html",
        depenses=depenses_filtrees,
        membres=groupe.membres,
        categories=categories,
        categorie_selectionnee=categorie,
        membre_selectionne=membre_id,
        date_debut=date_debut,
        date_fin=date_fin
    )


# ============================================
# 11. CALCUL DES SOLDES ET RÈGLEMENTS
# ============================================

@app.route("/soldes")
def soldes():

    # Récupérer les membres du groupe.
    membres = groupe.membres

    # Calculer les soldes de chaque membre.
    soldes_calcules = calculer_soldes(groupe)

    # Vérifier que la somme des soldes est égale à zéro.
    verifier_soldes(soldes_calcules)

    # Calculer les virements nécessaires.
    virements = regler(soldes_calcules)

    # Créer un dictionnaire pour retrouver les noms.
    noms_membres = {
        membre.id: membre.nom
        for membre in membres
    }

    return render_template(
        "soldes.html",
        membres=membres,
        soldes=soldes_calcules,
        virements=virements,
        noms_membres=noms_membres
    )


# ============================================
# 12. STATISTIQUES ET GRAPHIQUES
# ============================================

@app.route("/statistiques")
def statistiques():

    # Calcul des statistiques.
    total = calculer_total_depenses(groupe)

    total_paye, total_du = calculer_depenses_par_membre(groupe)

    depenses_categories = calculer_depenses_par_categorie(groupe)

    pourcentages = calculer_pourcentage_categories(groupe)

    depenses_mois = calculer_depenses_par_mois(groupe)

    nombre = calculer_nombre_depenses(groupe)

    moyenne = calculer_moyenne_depenses(groupe)

    # Récupération des noms des membres.
    noms_membres = {
        membre.id: membre.nom
        for membre in groupe.membres
    }

    # Génération des graphiques avec Matplotlib.
    graphiques = afficher_tous_les_graphiques(groupe)

    return render_template(
        "statistiques.html",
        total=total,
        total_paye=total_paye,
        total_du=total_du,
        depenses_categories=depenses_categories,
        pourcentages=pourcentages,
        depenses_mois=depenses_mois,
        nombre=nombre,
        moyenne=moyenne,
        noms_membres=noms_membres,
        graphiques=graphiques
    )

# ============================================
# 13. EXPORTATION DU BILAN DES RÈGLEMENTS
# ============================================

@app.route("/exporter/csv")
def exporter_csv():

    # Générer le fichier CSV
    exporter_bilan_csv(groupe)

    chemin = ROOT_DIR / "Exports" / "bilan.csv"

    # Télécharger le fichier
    return send_file(
        chemin,
        as_attachment=True,
        download_name="bilan.csv",
        mimetype="text/csv"
    )


@app.route("/exporter/txt")
def exporter_txt():

    # Générer le fichier TXT
    exporter_bilan_txt(groupe)

    chemin = ROOT_DIR / "Exports" / "bilan.txt"

    # Télécharger le fichier
    return send_file(
        chemin,
        as_attachment=True,
        download_name="bilan.txt",
        mimetype="text/plain"
    )


# ============================================
# 13. LANCEMENT DE L'APPLICATION
# ============================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
