# Redmine — Découpage du travail (à copier dans Redmine)

> Ce fichier contient le texte de toutes les tâches à créer dans Redmine.
> Claude n'a pas accès à ton instance Redmine : crée les issues manuellement
> en copiant-collant les blocs ci-dessous.
>
> **Statut du livrable** : ✅ = produit dans ce dépôt | ⬜ = action à faire par toi (Redmine, GitHub, soutenance)

**Projet Redmine** : Steel Energy Forecasting MVP

---

## Tâche parente
**One-Month Internship — Steel Industry Energy Consumption Forecasting**

Gère le projet d'un mois de prévision de consommation énergétique par machine
learning sur le dataset Steel Industry Energy Consumption. Couvre :
compréhension des données, EDA, pré-traitement, entraînement, évaluation,
dashboard et rapport final.

- Start Date : Semaine 1, Jour 1
- Due Date : fin de la Semaine 4
- Priority : High
- Assignee : Stagiaire — Reviewer : Mentor

---

## Issue 1 — Étudier le dataset et préparer le dictionnaire des données ✅
- Tracker : Task | Priority : High | Estimé : 6 h | Semaine 1

**Description** : Charger les données, inspecter les colonnes, comprendre chaque
variable, préparer un dictionnaire de données clair.

**Checklist** : Télécharger / Charger (pandas) / Nb lignes-colonnes / Noms de
colonnes / Types / Valeurs manquantes / Dictionnaire / Identifier cible + entrées.

**Livrables** : `notebooks/01_data_understanding.ipynb`, `data/README_data.md`
**État** : ✅ Fait.

---

## Issue 2 — Analyse exploratoire (EDA) ✅
- Tracker : Task | Priority : High | Estimé : 10 h | Semaine 1

**Description** : Analyser les tendances de consommation par des graphiques.

**Checklist** : Stats descriptives / Distribution Usage_kWh / Moyenne par
Load_Type / par Day_of_week / par WeekStatus / relations numériques /
heatmap corrélations / observations par graphique.

**Livrables** : `notebooks/02_eda.ipynb`, figures dans `reports/figures/`
**État** : ✅ Fait (6 graphiques + interprétations).

---

## Issue 3 — Pipeline de pré-traitement ✅
- Tracker : Task | Priority : High | Estimé : 8 h | Semaine 2

**Description** : Encoder les variables catégorielles, séparer train/test.

**Checklist** : Sélection features / cible / encodage / split / scaling /
sauvegarde dataset / code réutilisable.

**Livrables** : `notebooks/03_preprocessing.ipynb`, `src/data_preprocessing.py`,
`data/processed/processed_steel_energy.csv`
**État** : ✅ Fait.

---

## Issue 4 — Entraîner les modèles de régression de base ✅
- Tracker : Task | Priority : High | Estimé : 12 h | Semaine 2

**Modèles** : Linear Regression, Decision Tree, Random Forest, Gradient Boosting.

**Checklist** : Entraîner / Sauvegarder / Enregistrer résultats / Comparer /
Commenter chaque modèle.

**Livrables** : `notebooks/04_model_training.ipynb`, `src/train_models.py`,
modèles `.pkl` dans `models/`
**État** : ✅ Fait (4 modèles entraînés et sauvegardés).

---

## Issue 5 — Évaluer la performance des modèles ✅
- Tracker : Task | Priority : High | Estimé : 8 h | Semaine 2–3

**Métriques** : MAE, RMSE, MAPE, R².

**Checklist** : Prédire sur le test / Calculer les métriques / Tableau de
comparaison / Identifier le meilleur / Expliquer.

**Livrables** : `notebooks/05_model_evaluation.ipynb`, `reports/model_comparison.csv`
**État** : ✅ Fait. Meilleur modèle : **Random Forest** (R² 0.999, MAPE 1.4 %).

---

## Issue 6 — Améliorer le modèle (feature engineering + réglage) ✅
- Tracker : Task | Priority : Medium | Estimé : 10 h | Semaine 3

**Checklist** : Features temporelles (hour, month, is_weekend, shift) / réglage
Random Forest / Gradient Boosting / XGBoost optionnel / comparer / choisir final.

**Livrables** : `05_model_evaluation.ipynb` mis à jour, tableau final, modèle final
**État** : ✅ Fait (features temporelles ajoutées ; XGBoost optionnel, non installé
faute de `libomp`, mais supporté par le code).

---

## Issue 7 — Analyser les résultats de prédiction ✅
- Tracker : Task | Priority : Medium | Estimé : 8 h | Semaine 3

**Checklist** : Réel vs prédit / erreurs / erreurs par Load_Type / par
WeekStatus / importance des variables / interprétation.

**Livrables** : graphiques réel vs prédit, distribution d'erreurs, importance
des variables (`reports/figures/07`–`10`)
**État** : ✅ Fait.

---

## Issue 8 — Construire un dashboard de démonstration ✅
- Tracker : Feature | Priority : Medium | Estimé : 12 h | Semaine 4

**Sections** : aperçu données, graphiques de consommation, comparaison modèles,
réel vs prédit, importance des variables (+ prédiction en direct).

**Outil** : Streamlit.

**Livrables** : `dashboard/app.py`, `dashboard/requirements.txt`, captures d'écran
**État** : ✅ Fait (l'app démarre — testée, HTTP 200). ⬜ Captures d'écran à
prendre toi-même une fois lancée.

---

## Issue 9 — Rédiger le rapport technique final ✅
- Tracker : Task | Priority : High | Estimé : 12 h | Semaine 4

**Sections** : Introduction, données, méthodologie, EDA, modèles, résultats,
dashboard, conclusion & perspectives.

**Livrables** : `reports/final_report.docx`
**État** : ✅ Fait (rapport avec 8 figures et le tableau de résultats).

---

## Issue 10 — Préparer la présentation finale ✅
- Tracker : Task | Priority : High | Estimé : 6 h | Semaine 4

**Plan** : titre, motivation, dataset, EDA, méthodologie, modèles, résultats,
dashboard, conclusion, perspectives.

**Livrables** : `slides/final_presentation.pptx` (13 slides)
**État** : ✅ Fait.

---

## Issue 11 — Nettoyer le dépôt GitHub et écrire le README ✅
- Tracker : Task | Priority : Medium | Estimé : 5 h | Semaine 4

**Checklist** : organiser dossiers / supprimer fichiers inutiles /
requirements.txt / README clair / explication notebooks / explication dashboard.

**Livrables** : dépôt structuré, `README.md`, `requirements.txt`
**État** : ✅ Fait localement. ⬜ Le **push GitHub** reste à faire avec ton compte.

---

## Issue 12 — Revue finale et soutenance ⬜
- Tracker : Milestone | Priority : High | Estimé : 3 h | Fin Semaine 4

**Checklist** : présenter en 10 min / démontrer le dashboard / expliquer données
et modèles / expliquer la comparaison / répondre aux questions / soumettre.

**Livrables** : présentation, rapport, dépôt GitHub, dashboard
**État** : ⬜ À faire par toi (c'est toi qui présentes ; tout le support est prêt).

---

## Récapitulatif
- **Livrables produits** : Issues 1 à 11 (code, notebooks, modèles, figures,
  dashboard, rapport, slides, README).
- **À ta charge** : créer les issues dans Redmine, prendre les captures du
  dashboard, pousser sur GitHub, préparer/donner la soutenance (Issue 12),
  et — optionnel — installer XGBoost et enregistrer une vidéo démo.
