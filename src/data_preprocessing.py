"""
data_preprocessing.py
---------------------
Tout ce qui concerne la PREPARATION des donnees avant l'apprentissage :

1. add_time_features  : cree de nouvelles colonnes a partir de la date
                        (heure, equipe de travail, week-end...).
2. build_preprocessor : construit le "preparateur" qui met les nombres
                        a la meme echelle et transforme le texte en chiffres.
3. get_train_test     : separe les donnees en un jeu d'entrainement et un
                        jeu de test, et sauvegarde le fichier prepare.

Pourquoi preparer ? Un modele de machine learning ne comprend que des
nombres. Il faut donc transformer le texte (ex: "Monday") en nombres, et
mettre toutes les colonnes a une echelle comparable.
"""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split

from utils import (
    load_raw, TARGET, NUMERIC_FEATURES, CATEGORICAL_FEATURES, DATA_PROCESSED
)


def add_time_features(df):
    """
    Ajoute des colonnes utiles deduites de la date.
    - hour       : l'heure de la journee (0 a 23)
    - is_weekend : 1 si samedi/dimanche, sinon 0
    - shift      : l'equipe de travail (nuit / matin / apres-midi / soir)
    - month      : le mois (1 a 12)
    Ces colonnes aident le modele a "comprendre" les rythmes de l'usine.
    """
    df = df.copy()
    df["hour"] = df["date"].dt.hour
    df["month"] = df["date"].dt.month
    df["is_weekend"] = (df["date"].dt.dayofweek >= 5).astype(int)

    # On decoupe la journee en 4 tranches horaires (les "equipes").
    def _shift(h):
        if h < 6:
            return "night"
        elif h < 12:
            return "morning"
        elif h < 18:
            return "afternoon"
        return "evening"

    df["shift"] = df["hour"].apply(_shift)
    return df


# Listes des colonnes APRES ajout des nouvelles features.
ENGINEERED_NUMERIC = NUMERIC_FEATURES + ["hour", "month", "is_weekend"]
ENGINEERED_CATEGORICAL = CATEGORICAL_FEATURES + ["shift"]


def build_preprocessor(use_engineered=True):
    """
    Construit le 'preprocessor' : un objet qui sait, en une seule etape :
      - mettre les colonnes numeriques a la meme echelle (StandardScaler)
      - transformer les colonnes texte en colonnes 0/1 (OneHotEncoder)
    """
    if use_engineered:
        numeric = ENGINEERED_NUMERIC
        categorical = ENGINEERED_CATEGORICAL
    else:
        numeric = NUMERIC_FEATURES
        categorical = CATEGORICAL_FEATURES

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
        ]
    )
    return preprocessor, numeric, categorical


def get_train_test(use_engineered=True, test_size=0.2, random_state=42,
                   save=True):
    """
    Prepare les donnees et les coupe en 4 morceaux :
      X_train, X_test : les entrees (les "indices" donnes au modele)
      y_train, y_test : la bonne reponse (la consommation reelle)

    'train' = pour apprendre, 'test' = pour verifier sur des donnees
    jamais vues. On garde 20% pour le test par defaut.
    """
    df = load_raw()
    if use_engineered:
        df = add_time_features(df)
        feature_cols = ENGINEERED_NUMERIC + ENGINEERED_CATEGORICAL
    else:
        feature_cols = NUMERIC_FEATURES + CATEGORICAL_FEATURES

    X = df[feature_cols]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    if save:
        # On sauvegarde le tableau complet prepare (features + cible).
        processed = df[feature_cols + [TARGET]].copy()
        DATA_PROCESSED.parent.mkdir(parents=True, exist_ok=True)
        processed.to_csv(DATA_PROCESSED, index=False)
        print(f"Donnees preparees sauvegardees : {DATA_PROCESSED.name} "
              f"({len(processed)} lignes)")

    return X_train, X_test, y_train, y_test


if __name__ == "__main__":
    # Permet de lancer "python src/data_preprocessing.py" pour tester.
    X_train, X_test, y_train, y_test = get_train_test()
    print("X_train:", X_train.shape, "| X_test:", X_test.shape)
