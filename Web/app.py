
import sys
from pathlib import Path
from datetime import date

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)
from Services.gestion_groupe import creer_groupe

from Services.gestion_membres import (
    ajouter_membre,
    supprimer_membre,
    lister_membres
)

from Services.gestion_depenses import (
    ajouter_depense,
    modifier_depense,
    supprimer_depense,
    lister_depenses
)

from Persistence.sauvegarde import (
    sauvegarder_groupe,
    charger_groupe
)

#CONFIGURATION DES CHEMINS
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
    
app = Flask(
    __name__,
    template_folder="vues",
    static_folder="ressources",
    static_url_path="/ressources"
)
app.secret_key = "SplitEase_cle_secrete_2026"

## CHARGEMENT DU GROUPE
try:   
    groupe = charger_groupe()
except FileNotFoundError:
    groupe = None

@app.before_request
def verifier_groupe():
    # Sans groupe, l'utilisateur doit d'abord en créer un.
    if groupe is None:
        routes_autorisees = ["page_groupe", "static"]
        if request.endpoint not in routes_autorisees:
            return redirect(url_for("page_groupe"))

@app.route("/groupe", methods=["GET", "POST"])
def page_groupe():
    global groupe
    if request.method == "POST":
        nom = request.form.get("nom", "")
        # Si un groupe existe déjà, demander confirmation
        # avant de remplacer ses données.
        if groupe is not None:
            confirmation = request.form.get("confirmer_remplacement")
            if confirmation != "oui":
                flash(
                    "Confirme le remplacement du groupe actuel."
                )
                return redirect(url_for("page_groupe"))

        try:
            nouveau_groupe = creer_groupe(nom)
            # Remplacer le groupe courant
            groupe = nouveau_groupe
            # Sauvegarder immédiatement le nouveau groupe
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


# GESTION DES MEMBRES
@app.route("/membres", methods=["GET", "POST"])
def membres():
    if request.method == "POST":
        nom = request.form.get("nom", "")
        try:
            nouveau_membre = ajouter_membre(groupe, nom)

            flash(
                f"Le membre {nouveau_membre.nom} a été ajouté avec succès.")
        except ValueError as e:
            flash(str(e), "error")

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

        flash(
            f"Le membre {membre.nom} a été supprimé avec succès.",
            "success"
        )

    except ValueError as e:
        flash(str(e), "error")

    return redirect(url_for("membres"))

# GESTION DES DÉPENSES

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

            flash(
                "La dépense a été ajoutée avec succès.",
                "success"
            )

        except (ValueError, TypeError) as e:
            flash(str(e), "error")

        return redirect(url_for("depenses"))
    return render_template(
        "depenses.html",
        depenses=lister_depenses(groupe),
        membres=lister_membres(groupe),
        today=date.today().isoformat()
    )


@app.route(
    "/depenses/supprimer/<int:depense_id>",
    methods=["POST"]
)
def supprimer_depense_route(depense_id):

    try:
        supprimer_depense(groupe, depense_id)

        flash(
            "La dépense a été supprimée avec succès.",
            "success"
        )

    except ValueError as e:
        flash(str(e), "error")

    return redirect(url_for("depenses"))

@app.route("/filtres")
def filtres():

    return render_template(
        "filtres.html",
        groupe=groupe
    )

@app.route("/soldes")
def soldes():

    return render_template(
        "soldes.html",
        groupe=groupe
    )
    
@app.route("/statistiques")
def statistiques():

    return render_template(
        "statistiques.html",
        groupe=groupe
    )

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
