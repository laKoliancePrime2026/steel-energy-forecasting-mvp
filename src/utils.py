"""
utils.py
--------
Fonctions utilitaires partagees par tout le projet :
- chemins des dossiers (data, models, figures...)
- chargement du dataset brut
- listes des colonnes (cible, numeriques, categorielles)
- sauvegarde des figures matplotlib

Tout est centralise ici pour ne pas reecrire les memes chemins
dans chaque notebook.
"""
from pathlib import Path
import matplotlib.pyplot as plt

# --- Chemins du projet -------------------------------------------------
# Path(__file__) = ce fichier ; .parent.parent = racine du projet.
ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw" / "Steel_industry_data.csv"
DATA_PROCESSED = ROOT / "data" / "processed" / "processed_steel_energy.csv"
MODELS_DIR = ROOT / "models"
FIGURES_DIR = ROOT / "reports" / "figures"
REPORTS_DIR = ROOT / "reports"

# --- Definition des colonnes ------------------------------------------
# La variable que l'on cherche a predire (la "cible").
TARGET = "Usage_kWh"

# Colonnes numeriques (des nombres) utilisees comme entrees du modele.
NUMERIC_FEATURES = [
    "Lagging_Current_Reactive.Power_kVarh",
    "Leading_Current_Reactive_Power_kVarh",
    "CO2(tCO2)",
    "Lagging_Current_Power_Factor",
    "Leading_Current_Power_Factor",
    "NSM",
]

# Colonnes categorielles (du texte : lundi, weekend, etc.).
CATEGORICAL_FEATURES = ["WeekStatus", "Day_of_week", "Load_Type"]


def load_raw():
    """Charge le fichier CSV brut dans un tableau pandas (DataFrame)."""
    import pandas as pd
    df = pd.read_csv(DATA_RAW)
    # La colonne date est lue comme du texte ; on la convertit en vraie date.
    df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y %H:%M")
    return df


def save_fig(fig, name):
    """Sauvegarde une figure matplotlib dans reports/figures/ en PNG."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    path = FIGURES_DIR / name
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)
    print(f"Figure sauvegardee : {path.relative_to(ROOT)}")
    return path
