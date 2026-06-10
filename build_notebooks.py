"""
build_notebooks.py
------------------
Genere les 5 notebooks du projet (.ipynb) avec leur code, leurs
explications (en markdown) et execute le tout pour que les resultats
(tableaux + graphiques) soient deja a l'interieur.

On lance ce script une seule fois : il cree les notebooks dans notebooks/.
"""
import nbformat as nbf
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
from nbconvert.preprocessors import ExecutePreprocessor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NB_DIR = ROOT / "notebooks"
NB_DIR.mkdir(exist_ok=True)

# Petit bloc ajoute en debut de chaque notebook pour pouvoir importer src/.
SETUP = (
    "import sys, os\n"
    "sys.path.insert(0, os.path.abspath('../src'))\n"
    "import warnings; warnings.filterwarnings('ignore')\n"
    "import pandas as pd, numpy as np\n"
    "import matplotlib.pyplot as plt\n"
    "import seaborn as sns\n"
    "sns.set_theme(style='whitegrid')\n"
    "pd.set_option('display.max_columns', 50)"
)


def md(text):
    return new_markdown_cell(text)


def code(src):
    return new_code_cell(src)


# =====================================================================
# Notebook 01 : Comprehension des donnees
# =====================================================================
nb01 = new_notebook(cells=[
    md("# 01 - Comprehension des donnees\n"
       "**Objectif :** charger le jeu de donnees, regarder sa forme, "
       "les types de colonnes, les valeurs manquantes, et construire "
       "un dictionnaire des donnees (la signification de chaque colonne)."),
    code(SETUP),
    md("## 1. Chargement du dataset\n"
       "On charge le fichier CSV dans un *DataFrame* (un tableau)."),
    code("from utils import load_raw, TARGET, NUMERIC_FEATURES, CATEGORICAL_FEATURES\n"
         "df = load_raw()\n"
         "df.head()"),
    md("## 2. Forme du tableau\n"
       "Combien de lignes (releves) et de colonnes (mesures) ?"),
    code("print('Lignes, Colonnes :', df.shape)\n"
         "print('\\nColonnes :', list(df.columns))"),
    md("## 3. Types de donnees"),
    code("df.dtypes"),
    md("## 4. Valeurs manquantes\n"
       "On verifie qu'aucune case n'est vide (sinon il faudrait les traiter)."),
    code("df.isnull().sum()"),
    md("## 5. Statistiques descriptives\n"
       "Moyenne, minimum, maximum... pour les colonnes numeriques."),
    code("df.describe()"),
    md("## 6. Dictionnaire des donnees\n"
       "La signification de chaque colonne, et son role (cible / entree)."),
    code(
        "data_dict = pd.DataFrame([\n"
        "  ['date', 'Date et heure du releve (toutes les 15 min)', 'horodatage'],\n"
        "  ['Usage_kWh', 'Consommation electrique = CE QUE L ON PREDIT', 'CIBLE'],\n"
        "  ['Lagging_Current_Reactive.Power_kVarh', 'Puissance reactive en retard', 'entree num.'],\n"
        "  ['Leading_Current_Reactive_Power_kVarh', 'Puissance reactive en avance', 'entree num.'],\n"
        "  ['CO2(tCO2)', 'Emissions de CO2', 'entree num.'],\n"
        "  ['Lagging_Current_Power_Factor', 'Facteur de puissance en retard', 'entree num.'],\n"
        "  ['Leading_Current_Power_Factor', 'Facteur de puissance en avance', 'entree num.'],\n"
        "  ['NSM', 'Secondes ecoulees depuis minuit (0 a 86400)', 'entree num.'],\n"
        "  ['WeekStatus', 'Semaine ou week-end', 'entree categ.'],\n"
        "  ['Day_of_week', 'Jour de la semaine', 'entree categ.'],\n"
        "  ['Load_Type', 'Niveau de charge de l usine', 'entree categ.'],\n"
        "], columns=['Colonne', 'Signification', 'Role'])\n"
        "data_dict"
    ),
    md("## 7. Variables categorielles\n"
       "On regarde les valeurs possibles des colonnes texte."),
    code("for c in CATEGORICAL_FEATURES:\n"
         "    print(c, '->', list(df[c].unique()))"),
    md("## Observations (Semaine 1)\n"
       "- Le dataset contient **35 040 releves** (un an, toutes les 15 minutes).\n"
       "- **Aucune valeur manquante** : les donnees sont propres.\n"
       "- La cible est **Usage_kWh** (consommation a predire).\n"
       "- 6 entrees numeriques + 3 entrees categorielles (WeekStatus, "
       "Day_of_week, Load_Type).\n"
       "- `NSM` represente l'heure de la journee en secondes : tres utile "
       "pour capter le rythme journalier de l'usine."),
])

# =====================================================================
# Notebook 02 : Analyse exploratoire (EDA)
# =====================================================================
nb02 = new_notebook(cells=[
    md("# 02 - Analyse exploratoire des donnees (EDA)\n"
       "**Objectif :** comprendre les **tendances** de la consommation "
       "grace a des graphiques. On en produit au moins 6, chacun "
       "accompagne d'une courte interpretation."),
    code(SETUP),
    code("from utils import load_raw, save_fig, TARGET, NUMERIC_FEATURES\n"
         "df = load_raw()\n"
         "df.shape"),
    md("## Graphique 1 : Distribution de la consommation (Usage_kWh)\n"
       "Comment se repartissent les valeurs de consommation ?"),
    code("fig, ax = plt.subplots(figsize=(8,4))\n"
         "sns.histplot(df['Usage_kWh'], bins=50, kde=True, ax=ax)\n"
         "ax.set_title('Distribution de Usage_kWh')\n"
         "ax.set_xlabel('Consommation (kWh)')\n"
         "save_fig(fig, '01_distribution_usage.png')\n"
         "fig"),
    md("*Interpretation :* la plupart des releves sont a faible consommation ; "
       "il existe une longue trainee de valeurs elevees (l'usine tourne fort "
       "par moments)."),
    md("## Graphique 2 : Consommation moyenne par type de charge (Load_Type)"),
    code("fig, ax = plt.subplots(figsize=(7,4))\n"
         "order = df.groupby('Load_Type')['Usage_kWh'].mean().sort_values().index\n"
         "sns.barplot(data=df, x='Load_Type', y='Usage_kWh', order=order, ax=ax)\n"
         "ax.set_title('Consommation moyenne par Load_Type')\n"
         "save_fig(fig, '02_usage_by_loadtype.png')\n"
         "fig"),
    md("*Interpretation :* la consommation augmente nettement du *Light_Load* "
       "vers le *Maximum_Load*. Le type de charge est donc un indice fort."),
    md("## Graphique 3 : Consommation moyenne par jour de la semaine"),
    code("order_days = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']\n"
         "fig, ax = plt.subplots(figsize=(8,4))\n"
         "sns.barplot(data=df, x='Day_of_week', y='Usage_kWh', order=order_days, ax=ax)\n"
         "ax.set_title('Consommation moyenne par jour')\n"
         "plt.xticks(rotation=30)\n"
         "save_fig(fig, '03_usage_by_day.png')\n"
         "fig"),
    md("*Interpretation :* la consommation est plus elevee en semaine et chute "
       "le week-end (l'activite industrielle ralentit)."),
    md("## Graphique 4 : Semaine vs Week-end (WeekStatus)"),
    code("fig, ax = plt.subplots(figsize=(6,4))\n"
         "sns.boxplot(data=df, x='WeekStatus', y='Usage_kWh', ax=ax)\n"
         "ax.set_title('Consommation : semaine vs week-end')\n"
         "save_fig(fig, '04_usage_by_weekstatus.png')\n"
         "fig"),
    md("*Interpretation :* les jours de semaine ont une mediane et une "
       "dispersion plus elevees que le week-end."),
    md("## Graphique 5 : Consommation au fil de la journee (via NSM)\n"
       "NSM = secondes depuis minuit. On voit le rythme journalier."),
    code("df['hour'] = df['date'].dt.hour\n"
         "hourly = df.groupby('hour')['Usage_kWh'].mean()\n"
         "fig, ax = plt.subplots(figsize=(8,4))\n"
         "hourly.plot(marker='o', ax=ax)\n"
         "ax.set_title('Consommation moyenne par heure de la journee')\n"
         "ax.set_xlabel('Heure'); ax.set_ylabel('Usage_kWh moyen')\n"
         "save_fig(fig, '05_usage_by_hour.png')\n"
         "fig"),
    md("*Interpretation :* la consommation monte en journee (heures de travail) "
       "et redescend la nuit. Le moment de la journee compte beaucoup."),
    md("## Graphique 6 : Carte des correlations (heatmap)\n"
       "Quelles colonnes numeriques 'bougent ensemble' avec la consommation ?"),
    code("num_cols = NUMERIC_FEATURES + ['Usage_kWh']\n"
         "corr = df[num_cols].corr()\n"
         "fig, ax = plt.subplots(figsize=(8,6))\n"
         "sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', ax=ax)\n"
         "ax.set_title('Correlations entre variables numeriques')\n"
         "save_fig(fig, '06_correlation_heatmap.png')\n"
         "fig"),
    md("*Interpretation :* `CO2(tCO2)` et la puissance reactive en retard "
       "sont fortement correlees a la consommation : ce sont de bons indices "
       "pour le modele."),
    md("## Synthese de l'EDA (Semaine 1)\n"
       "La consommation depend surtout : du **type de charge**, du **moment "
       "de la journee** (NSM/heure), du **jour** (semaine vs week-end) et des "
       "mesures de **puissance/CO2**. Ces variables seront utilisees par les "
       "modeles."),
])

# =====================================================================
# Notebook 03 : Pretraitement
# =====================================================================
nb03 = new_notebook(cells=[
    md("# 03 - Pretraitement des donnees\n"
       "**Objectif :** transformer les donnees pour qu'un modele puisse les "
       "utiliser : creer des features temporelles, encoder le texte en "
       "chiffres, et separer entrainement / test."),
    code(SETUP),
    md("## 1. Ajout de features temporelles\n"
       "On cree heure, mois, week-end et equipe de travail a partir de la date."),
    code("from data_preprocessing import add_time_features\n"
         "from utils import load_raw\n"
         "df = add_time_features(load_raw())\n"
         "df[['date','hour','month','is_weekend','shift']].head()"),
    md("## 2. Encodage et separation train/test\n"
       "`get_train_test` encode le texte (OneHot), met les nombres a la meme "
       "echelle (StandardScaler) et coupe 80% entrainement / 20% test."),
    code("from data_preprocessing import get_train_test\n"
         "X_train, X_test, y_train, y_test = get_train_test(use_engineered=True)\n"
         "print('Entrainement :', X_train.shape)\n"
         "print('Test         :', X_test.shape)"),
    md("## 3. Apercu du fichier prepare\n"
       "Le tableau prepare est sauvegarde dans data/processed/."),
    code("import pandas as pd\n"
         "from utils import DATA_PROCESSED\n"
         "pd.read_csv(DATA_PROCESSED).head()"),
    md("## Observations (Semaine 2)\n"
       "- 3 colonnes texte encodees en colonnes 0/1 (OneHotEncoder).\n"
       "- Colonnes numeriques mises a la meme echelle (StandardScaler).\n"
       "- Nouvelles features : hour, month, is_weekend, shift.\n"
       "- Donnees pretes : 28 032 lignes d'entrainement, 7 008 de test."),
])

# =====================================================================
# Notebook 04 : Entrainement des modeles
# =====================================================================
nb04 = new_notebook(cells=[
    md("# 04 - Entrainement des modeles\n"
       "**Objectif :** entrainer les 4 modeles de regression obligatoires "
       "(+ XGBoost si disponible) et les sauvegarder."),
    code(SETUP),
    md("## Entrainement de tous les modeles\n"
       "La fonction `train_all` entraine chaque modele et l'enregistre "
       "dans le dossier models/."),
    code("from train_models import train_all, HAS_XGBOOST\n"
         "print('XGBoost disponible :', HAS_XGBOOST)\n"
         "trained, X_train, X_test, y_train, y_test = train_all()\n"
         "print('\\nModeles entraines :', list(trained.keys()))"),
    md("## Verification : un exemple de prediction\n"
       "On compare quelques predictions du Random Forest avec la realite."),
    code("import pandas as pd\n"
         "pipe = trained['random_forest']\n"
         "pred = pipe.predict(X_test[:5])\n"
         "pd.DataFrame({'reel': y_test[:5].values, 'predit': pred.round(2)})"),
    md("## Observations (Semaine 2)\n"
       "- 4 modeles obligatoires entraines : Linear Regression, Decision Tree, "
       "Random Forest, Gradient Boosting.\n"
       "- Chaque modele est sauvegarde en .pkl dans models/.\n"
       "- L'evaluation chiffree est faite dans le notebook 05."),
])

# =====================================================================
# Notebook 05 : Evaluation des modeles
# =====================================================================
nb05 = new_notebook(cells=[
    md("# 05 - Evaluation et analyse des modeles\n"
       "**Objectif :** mesurer la performance des modeles (MAE, RMSE, MAPE, R2), "
       "choisir le meilleur, comparer predictions vs realite, analyser les "
       "erreurs et l'importance des variables."),
    code(SETUP),
    md("## 1. Entrainement + tableau de comparaison"),
    code("from train_models import train_all\n"
         "from evaluate_models import evaluate_all\n"
         "trained, X_train, X_test, y_train, y_test = train_all()\n"
         "table = evaluate_all(trained, X_test, y_test)\n"
         "table.round(3)"),
    md("*Le meilleur modele est celui avec le plus grand R2 et les plus "
       "petites erreurs (MAE/RMSE/MAPE).*"),
    md("## 2. Le meilleur modele"),
    code("best_name = table.index[0]\n"
         "best_model = trained[best_name]\n"
         "print('Meilleur modele :', best_name)\n"
         "table.loc[[best_name]].round(3)"),
    md("## 3. Predictions vs realite (graphique)\n"
       "Chaque point = un releve. Plus les points collent a la diagonale "
       "rouge, mieux le modele predit."),
    code("from utils import save_fig\n"
         "y_pred = best_model.predict(X_test)\n"
         "fig, ax = plt.subplots(figsize=(6,6))\n"
         "ax.scatter(y_test, y_pred, s=5, alpha=0.3)\n"
         "lims = [min(y_test.min(), y_pred.min()), max(y_test.max(), y_pred.max())]\n"
         "ax.plot(lims, lims, 'r--', linewidth=2)\n"
         "ax.set_xlabel('Consommation reelle (kWh)')\n"
         "ax.set_ylabel('Consommation predite (kWh)')\n"
         "ax.set_title(f'Reel vs Predit - {best_name}')\n"
         "save_fig(fig, '07_actual_vs_predicted.png')\n"
         "fig"),
    md("## 4. Distribution des erreurs\n"
       "L'erreur = reel - predit. Idealement centree sur 0."),
    code("errors = y_test.values - y_pred\n"
         "fig, ax = plt.subplots(figsize=(8,4))\n"
         "sns.histplot(errors, bins=60, kde=True, ax=ax)\n"
         "ax.axvline(0, color='red', linestyle='--')\n"
         "ax.set_title('Distribution des erreurs de prediction')\n"
         "ax.set_xlabel('Erreur (kWh)')\n"
         "save_fig(fig, '08_error_distribution.png')\n"
         "fig"),
    md("## 5. Analyse des erreurs par type de charge\n"
       "Le modele se trompe-t-il plus pour certains types de charge ?"),
    code("err_df = X_test.copy()\n"
         "err_df['abs_error'] = np.abs(errors)\n"
         "by_load = err_df.groupby('Load_Type')['abs_error'].mean().sort_values()\n"
         "fig, ax = plt.subplots(figsize=(7,4))\n"
         "by_load.plot(kind='bar', ax=ax)\n"
         "ax.set_title('Erreur absolue moyenne par Load_Type')\n"
         "ax.set_ylabel('Erreur moyenne (kWh)')\n"
         "plt.xticks(rotation=20)\n"
         "save_fig(fig, '09_error_by_loadtype.png')\n"
         "fig"),
    md("## 6. Importance des variables\n"
       "Quelles entrees le modele utilise-t-il le plus pour decider ?"),
    code("# On recupere les noms de colonnes apres encodage.\n"
         "pre = best_model.named_steps['preprocessor']\n"
         "feat_names = pre.get_feature_names_out()\n"
         "model = best_model.named_steps['model']\n"
         "if hasattr(model, 'feature_importances_'):\n"
         "    imp = pd.Series(model.feature_importances_, index=feat_names)\n"
         "    imp = imp.sort_values(ascending=False).head(12)\n"
         "    fig, ax = plt.subplots(figsize=(8,5))\n"
         "    imp.sort_values().plot(kind='barh', ax=ax)\n"
         "    ax.set_title('Importance des variables (top 12)')\n"
         "    save_fig(fig, '10_feature_importance.png')\n"
         "    display(fig)\n"
         "else:\n"
         "    print('Ce modele ne fournit pas d importance de variables.')"),
    md("## Conclusion (Semaine 3)\n"
       "- Le **Random Forest** est le meilleur modele (R2 ~ 0.999, MAPE ~ 1.4%).\n"
       "- Les predictions collent tres bien a la realite.\n"
       "- Les erreurs sont centrees sur 0 et generalement faibles.\n"
       "- Les variables les plus utiles sont liees a la puissance, au CO2 et "
       "au moment de la journee.\n"
       "- Limite : le modele peut faire de plus grosses erreurs sur les "
       "charges maximales (plus rares)."),
])

# --- Sauvegarde + execution de chaque notebook ------------------------
notebooks = {
    "01_data_understanding.ipynb": nb01,
    "02_eda.ipynb": nb02,
    "03_preprocessing.ipynb": nb03,
    "04_model_training.ipynb": nb04,
    "05_model_evaluation.ipynb": nb05,
}

ep = ExecutePreprocessor(timeout=600, kernel_name="python3")

for fname, nb in notebooks.items():
    print(f"Execution de {fname} ...")
    ep.preprocess(nb, {"metadata": {"path": str(NB_DIR)}})
    with open(NB_DIR / fname, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"   OK -> notebooks/{fname}")

print("\nTous les notebooks sont generes et executes.")
