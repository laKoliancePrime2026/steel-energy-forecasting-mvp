"""
train_models.py
---------------
Entrainement des modeles de machine learning.

Un "modele" est une recette mathematique qui apprend le lien entre
les entrees (puissance, heure, type de charge...) et la consommation
reelle. On en entraine plusieurs pour comparer lequel devine le mieux.

Modeles entraines (les 4 obligatoires du sujet) :
  - Linear Regression        : trace la "meilleure droite" moyenne
  - Decision Tree            : une suite de questions oui/non
  - Random Forest            : une foret d'arbres qui votent ensemble
  - Gradient Boosting        : des arbres qui corrigent les erreurs des precedents
  - XGBoost (optionnel)      : version optimisee du boosting, si disponible

Chaque modele est mis dans un "Pipeline" = preparation des donnees
+ modele, le tout en un seul objet facile a sauvegarder et reutiliser.
"""
import joblib
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor

from data_preprocessing import build_preprocessor, get_train_test
from utils import MODELS_DIR

# XGBoost est optionnel : on essaie de l'importer, sinon on continue sans.
try:
    from xgboost import XGBRegressor
    HAS_XGBOOST = True
except Exception:
    HAS_XGBOOST = False


def get_models():
    """Renvoie un dictionnaire {nom: modele} avec les modeles a entrainer."""
    models = {
        "linear_regression": LinearRegression(),
        "decision_tree": DecisionTreeRegressor(random_state=42),
        "random_forest": RandomForestRegressor(
            n_estimators=100, random_state=42, n_jobs=-1
        ),
        "gradient_boosting": GradientBoostingRegressor(random_state=42),
    }
    if HAS_XGBOOST:
        models["xgboost"] = XGBRegressor(
            n_estimators=200, learning_rate=0.1, random_state=42, n_jobs=-1
        )
    return models


def build_pipeline(model, use_engineered=True):
    """Colle ensemble la preparation des donnees et le modele."""
    preprocessor, _, _ = build_preprocessor(use_engineered=use_engineered)
    return Pipeline(steps=[("preprocessor", preprocessor), ("model", model)])


def train_all(use_engineered=True, save=True):
    """
    Entraine tous les modeles sur le jeu d'entrainement et les sauvegarde
    dans le dossier models/ (fichiers .pkl).
    Renvoie : les pipelines entraines + les jeux de test pour l'evaluation.
    """
    X_train, X_test, y_train, y_test = get_train_test(
        use_engineered=use_engineered, save=save
    )
    trained = {}
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    for name, model in get_models().items():
        print(f"Entrainement : {name} ...")
        pipe = build_pipeline(model, use_engineered=use_engineered)
        pipe.fit(X_train, y_train)          # <- l'apprentissage se passe ici
        trained[name] = pipe
        if save:
            path = MODELS_DIR / f"{name}.pkl"
            joblib.dump(pipe, path)         # <- on enregistre le modele appris
            print(f"   sauvegarde -> {path.name}")

    return trained, X_train, X_test, y_train, y_test


if __name__ == "__main__":
    train_all()
    print("Tous les modeles sont entraines et sauvegardes.")
