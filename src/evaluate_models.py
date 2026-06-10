"""
evaluate_models.py
------------------
Evaluation des modeles : on mesure a quel point chaque modele se trompe.

On utilise 4 mesures (metriques) classiques pour la regression :
  - MAE  : erreur moyenne, en kWh. Plus c'est petit, mieux c'est.
  - RMSE : comme MAE mais penalise plus les grosses erreurs. Petit = mieux.
  - MAPE : erreur moyenne en POURCENTAGE. Petit = mieux.
  - R2   : note entre 0 et 1. 1 = parfait, 0 = nul. Grand = mieux.

On compare ainsi tous les modeles dans un tableau et on choisit le meilleur.
"""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from utils import REPORTS_DIR


def mape(y_true, y_pred):
    """Erreur absolue moyenne en pourcentage (en %)."""
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    # On evite de diviser par zero en ignorant les valeurs nulles.
    mask = y_true != 0
    return np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100


def compute_metrics(y_true, y_pred):
    """Calcule les 4 metriques pour une serie de predictions."""
    mse = mean_squared_error(y_true, y_pred)
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": np.sqrt(mse),
        "MAPE(%)": mape(y_true, y_pred),
        "R2": r2_score(y_true, y_pred),
    }


def evaluate_all(trained_models, X_test, y_test, save=True):
    """
    Evalue tous les modeles sur le jeu de test et renvoie un tableau
    de comparaison trie du meilleur au moins bon (selon R2).
    """
    rows = []
    for name, pipe in trained_models.items():
        y_pred = pipe.predict(X_test)
        metrics = compute_metrics(y_test, y_pred)
        metrics["model"] = name
        rows.append(metrics)

    table = pd.DataFrame(rows).set_index("model")
    table = table.sort_values("R2", ascending=False)  # meilleur en haut

    if save:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        out = REPORTS_DIR / "model_comparison.csv"
        table.to_csv(out)
        print(f"Tableau de comparaison sauvegarde : {out.name}")

    return table


if __name__ == "__main__":
    from train_models import train_all
    trained, X_train, X_test, y_train, y_test = train_all()
    table = evaluate_all(trained, X_test, y_test)
    print(table.round(3))
