# Steel Industry Energy Consumption Forecasting (MVP)

Projet de stage (un mois) : prédire la **consommation électrique** (`Usage_kWh`)
d'une usine d'acier à l'aide du **machine learning**, à partir du jeu de données
*Steel Industry Energy Consumption* (UCI).

## Objectif
À partir de mesures simples (puissance réactive, CO2, facteurs de puissance,
moment de la journée, type de charge), on entraîne des modèles à **deviner**
la consommation électrique, puis on les compare pour choisir le meilleur.

## Résultats principaux

| Modèle | MAE | RMSE | MAPE (%) | R² |
|--------|-----|------|----------|-----|
| **Random Forest** 🏆 | 0.364 | 1.071 | 1.41 | 0.999 |
| Decision Tree | 0.553 | 1.444 | 1.97 | 0.998 |
| Gradient Boosting | 1.722 | 2.859 | 9.99 | 0.993 |
| Linear Regression | 2.581 | 4.215 | 19.05 | 0.984 |

Le **Random Forest** prédit la consommation avec une erreur moyenne de seulement
**1,4 %** (R² ≈ 0,999).

## Structure du projet

```
steel-energy-forecasting-mvp/
├── data/
│   ├── raw/                 # données brutes (CSV original UCI)
│   ├── processed/           # données préparées
│   └── README_data.md       # dictionnaire des données
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_preprocessing.ipynb
│   ├── 04_model_training.ipynb
│   └── 05_model_evaluation.ipynb
├── src/
│   ├── utils.py             # chemins, chargement, sauvegarde figures
│   ├── data_preprocessing.py# features, encodage, split train/test
│   ├── train_models.py      # entraînement des 4 modèles
│   └── evaluate_models.py   # métriques MAE/RMSE/MAPE/R²
├── models/                  # modèles entraînés (.pkl)
├── dashboard/
│   ├── app.py               # tableau de bord Streamlit
│   └── requirements.txt
├── reports/
│   ├── figures/             # 10 graphiques (PNG)
│   ├── model_comparison.csv # tableau de comparaison
│   └── final_report.docx    # rapport technique
├── slides/
│   └── final_presentation.pptx
├── build_notebooks.py       # génère/exécute les notebooks
├── build_report.py          # génère le rapport Word
├── build_slides.py          # génère les slides
├── requirements.txt
└── README.md
```

## Installation

```bash
cd steel-energy-forecasting-mvp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> Le modèle optionnel **XGBoost** nécessite `libomp` sur Mac (`brew install libomp`).
> Sans lui, les 4 modèles obligatoires fonctionnent normalement.

## Comment lancer chaque partie

**1. Entraîner et évaluer les modèles** (régénère les `.pkl` et le tableau) :
```bash
.venv/bin/python src/evaluate_models.py
```
> ℹ️ Les modèles `.pkl` ne sont pas inclus dans le dépôt (trop volumineux pour
> GitHub : limite 100 Mo). Lance cette commande une fois après avoir cloné le
> projet pour les générer. Voir `models/README.md`.

**2. Ouvrir les notebooks** (cahiers de travail avec résultats) :
```bash
.venv/bin/jupyter notebook
# puis ouvrir les fichiers du dossier notebooks/
```

**3. Lancer le tableau de bord interactif** :
```bash
.venv/bin/streamlit run dashboard/app.py
```

**4. Régénérer le rapport et les slides** :
```bash
.venv/bin/python build_report.py
.venv/bin/python build_slides.py
```

## Méthodologie (résumé)
1. **Compréhension des données** : 35 040 relevés, aucune valeur manquante.
2. **EDA** : la consommation dépend du type de charge, de l'heure et du jour.
3. **Pré-traitement** : features temporelles + encodage (OneHot) + mise à l'échelle.
4. **Modélisation** : 4 modèles de régression (+ XGBoost optionnel).
5. **Évaluation** : comparaison via MAE, RMSE, MAPE, R².
6. **Restitution** : dashboard, rapport et slides.

## Reproductibilité
Toutes les étapes utilisent `random_state=42` ; relancer
`src/evaluate_models.py` reproduit exactement les mêmes résultats.
