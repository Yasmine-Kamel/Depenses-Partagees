# 💰 SplitEase — Application de gestion des dépenses partagées

**SplitEase** est une application web développée en Python permettant à un groupe de personnes de gérer et de répartir facilement les dépenses communes, notamment dans le cadre d'un voyage, d'une colocation ou d'une association.

L'application calcule automatiquement les soldes de chaque membre et propose une organisation optimisée des remboursements afin de réduire le nombre de virements nécessaires.

---

## ✨ Fonctionnalités principales

### 👥 Gestion du groupe et des membres

- Création d'un groupe avec un nom personnalisé.
- Ajout et suppression de membres.
- Vérification de l'unicité des noms des membres.
- Protection contre la suppression d'un membre ayant des dépenses non réglées.

### 💳 Gestion des dépenses

- Ajout, modification et suppression des dépenses.
- Enregistrement de la date, du montant, du payeur et des bénéficiaires.
- Sélection de plusieurs bénéficiaires.
- Répartition équitable des dépenses.
- Organisation des dépenses par catégorie.
- Gestion du statut : réglée ou non réglée.
- Tri des dépenses par date et par montant.

### 🔎 Filtres et recherche

- Filtrage par catégorie.
- Filtrage par membre.
- Filtrage par période.
- Combinaison de plusieurs critères de recherche.

### ⚖️ Calcul des soldes et règlements

- Calcul automatique des soldes individuels.
- Identification des débiteurs et des créditeurs.
- Génération de virements optimisés.
- Réduction du nombre de transactions nécessaires.

### 📊 Statistiques et visualisations

- Calcul du montant total des dépenses.
- Calcul de la dépense moyenne.
- Analyse des dépenses par membre.
- Répartition des dépenses par catégorie.
- Suivi de l'évolution mensuelle.
- Visualisation graphique avec Matplotlib.

### 📁 Sauvegarde et exportation

- Sauvegarde des données au format JSON.
- Chargement automatique du groupe enregistré.
- Exportation du bilan des règlements au format CSV et TXT.

---

## 🛠️ Technologies utilisées

| Technologie  | Utilisation                              |
| ------------ | ---------------------------------------- |
| Python       | Logique métier et traitement des données |
| Flask        | Développement de l'application web       |
| HTML5        | Structure des pages                      |
| CSS3         | Mise en forme et interface utilisateur   |
| Matplotlib   | Génération des graphiques                |
| JSON         | Persistance des données                  |
| Git & GitHub | Gestion de versions et collaboration     |

---

## 🏗️ Architecture du projet

Le projet suit une organisation modulaire séparant les modèles, les services métier, la persistance, les statistiques, les exports et l'interface web.

```text
Depenses-Partagees/
│
├── Models/
│   ├── __init__.py
│   ├── groupe.py
│   ├── membre.py
│   └── depence.py
│
├── Services/
│   ├── __init__.py
│   ├── gestion_groupe.py
│   ├── gestion_membres.py
│   ├── gestion_depenses.py
│   ├── calcul_soldes.py
│   ├── reglement.py
│   └── filtres.py
│
├── Analytics/
│   ├── __init__.py
│   ├── statistiques.py
│   └── graphiques.py
│
├── Persistence/
│   ├── __init__.py
│   └── sauvegarde.py
│
├── Exports/
│   ├── __init__.py
│   └── exportation.py
│
├── Web/
│   ├── __init__.py
│   ├── app.py
│   ├── vues/
│   └── ressources/
│
├── Data/
│   └── groupe.json
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation et configuration

### 1. Prérequis

- Python 3.10 ou version ultérieure.
- pip.
- Git.

### 2. Cloner le dépôt

```bash
git clone https://github.com/Yasmine-Kamel/Depenses-Partagees.git
```

Accéder au projet :

```bash
cd Depenses-Partagees
```

### 3. Créer un environnement virtuel

Sous Windows :

```bash
python -m venv .venv
```

Activer l'environnement :

```bash
.venv\Scripts\activate
```

Sous Linux ou macOS :

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 5. Lancer l'application

```bash
python -m Web.app
```

Ouvrir ensuite le navigateur à l'adresse :

```text
http://127.0.0.1:5000
```

---

## 💡 Gestion des montants

Les montants sont stockés en **millimes entiers** afin d'éviter les erreurs de précision liées aux nombres décimaux.

Exemple :

- 10,000 TND = 10 000 millimes.
- 25,500 TND = 25 500 millimes.
- 100,000 TND = 100 000 millimes.

La répartition des dépenses tient compte des éventuels restes de division afin de conserver l'équilibre exact des montants.

---

## 📌 Exemple d'utilisation

Un groupe de trois personnes partage une dépense de 90 TND :

| Membre |     Situation |
| ------ | ------------: |
| Ali    | A payé 90 TND |
| Sara   |  Bénéficiaire |
| Omar   |  Bénéficiaire |

Chaque membre supporte une part de 30 TND.

Les soldes calculés sont :

- Ali : +60 TND.
- Sara : -30 TND.
- Omar : -30 TND.

Les remboursements nécessaires sont :

- Sara verse 30 TND à Ali.
- Omar verse 30 TND à Ali.

Ainsi, les trois membres équilibrent leurs dépenses avec seulement deux virements.

---

## 👩‍💻 Projet académique

Projet de développement Python réalisé dans le cadre d'un travail académique en équipe.

**Objectif :** concevoir une application modulaire permettant de simplifier la gestion des dépenses communes et l'équilibrage des comptes entre plusieurs personnes.

---

## 📄 Licence

Projet académique. Toute réutilisation ou adaptation doit mentionner le projet d'origine.
