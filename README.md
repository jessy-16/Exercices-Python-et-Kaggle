# Exercices Python et Kaggle

Exercices du module **Python pour l'analyse de données** (HETIC, bachelor Data et IA) : des bases du langage jusqu'à l'analyse et la visualisation d'un vrai jeu de données avec pandas, Matplotlib et Seaborn.

Le dépôt contient un dossier par exercice. Les exercices 01 à 05 sont des scripts Python (`.py`), les exercices 06 à 12 des notebooks Jupyter (`.ipynb`).

## Installation

Prérequis : Python 3.12 et Git.

```bash
git clone https://github.com/jessy-16/Exercices-Python-et-Kaggle.git
cd Exercices-Python-et-Kaggle
python3 -m venv .venv
```

Activer l'environnement virtuel :

```bash
# macOS et Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Installer les bibliothèques :

```bash
pip install -r requirements.txt
```

## Exécuter les exercices

**Scripts (01 à 05)** : depuis le dossier de l'exercice.

```bash
cd exercice-01
python3 exercice.py
```

Pour l'exercice 05, lancer `main.py`, qui importe les fonctions de `outils.py` :

```bash
cd exercice-05
python3 main.py
```

**Notebooks (06 à 12)** : ouvrir le fichier `exercice.ipynb` dans VS Code, choisir le kernel `.venv` en haut à droite, puis **Run All**.

> L'exercice 08 produit le fichier `data/titanic_propre.csv`, utilisé ensuite par les exercices 09, 10 et 12. Il faut donc exécuter l'exercice 08 avant ceux-là.

## Structure

```
Exercices-Python-et-Kaggle/
├── exercice-01/ à exercice-05/   scripts .py
├── exercice-06/ à exercice-12/   notebooks .ipynb
├── exercice-12/figures/          graphiques enregistrés
├── data/
│   └── titanic_propre.csv        produit par l'exercice 08
├── requirements.txt
├── .gitignore
└── README.md
```

## Les exercices

### Bases de Python

| Exercice | Sujet | Notions |
|---|---|---|
| 01 | Variables et calculs | Variables, types, conversion `float()`, f-strings |
| 02 | Classer avec des conditions | `if` / `elif` / `else`, cas limites, années bissextiles |
| 03 | Une semaine de températures | Listes, boucles `for`, `enumerate`, compréhension de liste |
| 04 | Le chiffre d'affaires d'un café | Dictionnaires, liste de dictionnaires, recherche du maximum |
| 05 | Un module de notes | Fonctions, `return`, module personnel (`outils.py`), `try` / `except` |

### pandas et analyse de données

| Exercice | Sujet | Notions |
|---|---|---|
| 06 | Premier contact avec le Titanic | `shape`, `dtypes`, `info()`, valeurs manquantes, `value_counts()` |
| 07 | Interroger les passagers | Filtres, `sort_values`, proportions, taux de survie |
| 08 | Nettoyer et justifier | Doublons, imputation par groupe, colonnes redondantes, types, valeurs aberrantes, journal de nettoyage |
| 09 | Répondre à des questions | `groupby`, `pivot_table`, `crosstab`, `pd.cut` |
| 10 | Enrichir par une jointure | `merge`, `how="left"` / `"inner"`, contrôle du nombre de lignes |
| 11 | Un mois de taxis à New York | Dates, `.dt`, `resample`, durées aberrantes |
| 12 | Cinq graphiques, cinq réponses | Matplotlib et Seaborn : histogramme, barres, boîtes, courbe, nuage de points |

## Données

Les jeux de données sont chargés directement avec Seaborn, sans fichier à télécharger :

- `sns.load_dataset("titanic")` : 891 passagers du Titanic, 15 colonnes
- `sns.load_dataset("taxis")` : 6 433 courses de taxi à New York, mars 2019

Si le réseau bloque GitHub, placer le CSV dans `data/` et le charger avec `pd.read_csv("data/titanic.csv")`.

## Bibliothèques

Listées dans `requirements.txt` : pandas, matplotlib, seaborn, jupyter.
