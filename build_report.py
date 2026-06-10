"""
build_report.py
---------------
Genere le rapport technique final (reports/final_report.docx) en
reprenant les vrais resultats (tableau de comparaison) et les
graphiques sauvegardes dans reports/figures/.

Structure (suivant le sujet) :
  1. Introduction
  2. Donnees et methodologie
  3. Analyse exploratoire
  4. Modeles de machine learning
  5. Resultats experimentaux
  6. Demo (dashboard)
  7. Conclusion et perspectives
"""
from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "reports" / "figures"
COMP = pd.read_csv(ROOT / "reports" / "model_comparison.csv", index_col=0)

doc = Document()

# --- Styles de base ----------------------------------------------------
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)


def h1(text):
    doc.add_heading(text, level=1)


def h2(text):
    doc.add_heading(text, level=2)


def p(text):
    doc.add_paragraph(text)


def bullet(text):
    doc.add_paragraph(text, style="List Bullet")


def add_figure(name, caption, width=5.5):
    path = FIG / name
    if path.exists():
        doc.add_picture(str(path), width=Inches(width))
        last = doc.paragraphs[-1]
        last.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap = doc.add_paragraph(caption)
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.runs[0].italic = True
        cap.runs[0].font.size = Pt(9)


# --- Page de titre -----------------------------------------------------
title = doc.add_heading(
    "Prevision de la consommation energetique\n"
    "dans l'industrie de l'acier par apprentissage automatique", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub = doc.add_paragraph("Rapport de stage - Projet d'un mois")
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.runs[0].font.size = Pt(14)
meta = doc.add_paragraph("Dataset : Steel Industry Energy Consumption (UCI)")
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_page_break()

# --- Chapitre 1 : Introduction ----------------------------------------
h1("1. Introduction")
h2("1.1 Contexte : la fabrication intelligente")
p("L'industrie moderne cherche a optimiser sa consommation d'energie pour "
  "reduire ses couts et son empreinte carbone. Dans une usine d'acier, la "
  "consommation electrique varie fortement selon l'activite, l'heure et le "
  "type de charge. Pouvoir la prevoir permet de mieux planifier la production "
  "et d'identifier les gaspillages.")
h2("1.2 Importance de la prevision de consommation")
p("La prevision de la consommation energetique est un element cle de l'usine "
  "intelligente (smart manufacturing). Elle aide a anticiper les pics de "
  "demande, a equilibrer la charge et a detecter des comportements anormaux.")
h2("1.3 Objectifs du projet")
bullet("Comprendre et analyser les donnees de consommation d'une usine d'acier.")
bullet("Construire des modeles d'apprentissage automatique pour predire Usage_kWh.")
bullet("Comparer plusieurs modeles de regression avec des metriques standard.")
bullet("Fournir un tableau de bord et un rapport presentant les resultats.")
h2("1.4 Presentation du jeu de donnees")
p("Le jeu de donnees 'Steel Industry Energy Consumption' provient du depot UCI. "
  "Il contient 35 040 releves (un an, un releve toutes les 15 minutes) et "
  "11 colonnes. La variable cible est Usage_kWh (consommation en kWh).")

# --- Chapitre 2 : Donnees et methodologie ------------------------------
h1("2. Donnees et methodologie")
h2("2.1 Description du jeu de donnees")
p("Chaque ligne correspond a un releve de 15 minutes. Les colonnes decrivent "
  "la puissance reactive (en retard et en avance), le facteur de puissance, "
  "les emissions de CO2, le temps (NSM = secondes depuis minuit), ainsi que "
  "des informations calendaires (jour, semaine/week-end, type de charge).")
h2("2.2 Variable cible")
p("La cible a predire est Usage_kWh : la consommation electrique du releve.")
h2("2.3 Variables d'entree")
bullet("Numeriques : puissance reactive (retard/avance), CO2, facteurs de puissance, NSM.")
bullet("Categorielles : WeekStatus, Day_of_week, Load_Type.")
bullet("Creees : hour, month, is_weekend, shift (a partir de la date).")
h2("2.4 Etapes de pretraitement")
bullet("Verification des valeurs manquantes (aucune dans ce jeu de donnees).")
bullet("Creation de features temporelles a partir de la date.")
bullet("Encodage des variables categorielles (OneHotEncoder).")
bullet("Mise a l'echelle des variables numeriques (StandardScaler).")
h2("2.5 Separation entrainement / test")
p("Les donnees sont separees en 80 % d'entrainement (28 032 lignes) et "
  "20 % de test (7 008 lignes). Le modele apprend sur l'entrainement et est "
  "evalue sur le test, jamais vu pendant l'apprentissage.")
h2("2.6 Metriques d'evaluation")
bullet("MAE : erreur absolue moyenne (kWh). Plus petit = mieux.")
bullet("RMSE : racine de l'erreur quadratique moyenne (penalise les grosses erreurs).")
bullet("MAPE : erreur moyenne en pourcentage.")
bullet("R2 : qualite de l'ajustement (1 = parfait, 0 = nul).")

# --- Chapitre 3 : EDA --------------------------------------------------
h1("3. Analyse exploratoire des donnees")
p("Cette section presente les principales tendances observees dans les donnees.")
add_figure("01_distribution_usage.png",
           "Figure 1 - Distribution de la consommation Usage_kWh.")
p("La majorite des releves correspondent a une faible consommation, avec une "
  "trainee de valeurs elevees lors des pics de production.")
add_figure("02_usage_by_loadtype.png",
           "Figure 2 - Consommation moyenne par type de charge.")
p("La consommation augmente nettement du Light_Load vers le Maximum_Load : "
  "le type de charge est un indicateur fort.")
add_figure("05_usage_by_hour.png",
           "Figure 3 - Consommation moyenne selon l'heure de la journee.")
p("La consommation suit un rythme journalier : elle monte aux heures de "
  "travail et redescend la nuit.")
add_figure("06_correlation_heatmap.png",
           "Figure 4 - Correlations entre variables numeriques.")
p("Les emissions de CO2 et la puissance reactive en retard sont fortement "
  "correlees a la consommation.")

# --- Chapitre 4 : Modeles ----------------------------------------------
h1("4. Modeles de machine learning")
p("Quatre modeles de regression obligatoires ont ete entraines :")
bullet("Regression lineaire : trace la meilleure relation lineaire moyenne.")
bullet("Arbre de decision : enchaine des questions oui/non pour estimer la valeur.")
bullet("Foret aleatoire (Random Forest) : moyenne de nombreux arbres de decision.")
bullet("Gradient Boosting : arbres successifs corrigeant les erreurs precedentes.")
p("Un modele XGBoost (optionnel) peut etre ajoute si la bibliotheque est "
  "installee. Chaque modele est integre dans un pipeline qui realise "
  "automatiquement le pretraitement puis la prediction.")

# --- Chapitre 5 : Resultats --------------------------------------------
h1("5. Resultats experimentaux")
h2("5.1 Tableau de comparaison des modeles")
table = doc.add_table(rows=1, cols=5)
table.style = "Light Grid Accent 1"
hdr = table.rows[0].cells
for i, c in enumerate(["Modele", "MAE", "RMSE", "MAPE (%)", "R2"]):
    hdr[i].text = c
for name, r in COMP.iterrows():
    cells = table.add_row().cells
    cells[0].text = name
    cells[1].text = f"{r['MAE']:.3f}"
    cells[2].text = f"{r['RMSE']:.3f}"
    cells[3].text = f"{r['MAPE(%)']:.2f}"
    cells[4].text = f"{r['R2']:.3f}"
best = COMP.index[0]
p("")
p(f"Le meilleur modele est le {best} avec un R2 de {COMP.loc[best,'R2']:.3f} "
  f"et une erreur moyenne (MAPE) de seulement {COMP.loc[best,'MAPE(%)']:.2f} %.")
h2("5.2 Predictions vs realite")
add_figure("07_actual_vs_predicted.png",
           "Figure 5 - Consommation reelle vs predite (meilleur modele).")
p("Les points se concentrent le long de la diagonale, ce qui indique des "
  "predictions tres proches de la realite.")
h2("5.3 Analyse des erreurs")
add_figure("08_error_distribution.png",
           "Figure 6 - Distribution des erreurs de prediction.")
p("Les erreurs sont centrees sur zero et generalement faibles.")
add_figure("09_error_by_loadtype.png",
           "Figure 7 - Erreur absolue moyenne par type de charge.")
p("Le modele est legerement moins precis sur les charges maximales, plus rares.")
h2("5.4 Importance des variables")
add_figure("10_feature_importance.png",
           "Figure 8 - Importance des variables (Random Forest).")
p("Les variables liees a la puissance, au CO2 et au moment de la journee sont "
  "les plus utilisees par le modele.")

# --- Chapitre 6 : Dashboard --------------------------------------------
h1("6. Demonstration : tableau de bord")
p("Un tableau de bord interactif a ete developpe avec Streamlit. Il comprend :")
bullet("Un apercu du jeu de donnees et des statistiques.")
bullet("Des visualisations de la consommation.")
bullet("Le tableau de comparaison des modeles.")
bullet("L'importance des variables.")
bullet("Un outil de prediction en direct (on choisit des valeurs, le modele predit).")
p("Lancement : .venv/bin/streamlit run dashboard/app.py")

# --- Chapitre 7 : Conclusion -------------------------------------------
h1("7. Conclusion et perspectives")
h2("7.1 Synthese des resultats")
p(f"Le projet montre qu'il est possible de predire la consommation electrique "
  f"d'une usine d'acier avec une grande precision. Le {best} atteint un R2 de "
  f"{COMP.loc[best,'R2']:.3f}, soit des predictions quasi parfaites.")
h2("7.2 Limites")
bullet("Les donnees proviennent d'une seule usine et d'une seule annee.")
bullet("Les charges maximales, plus rares, sont un peu moins bien predites.")
bullet("Un R2 tres eleve peut aussi refleter des variables tres correlees a la cible.")
h2("7.3 Perspectives")
bullet("Detection d'anomalies de consommation.")
bullet("Modeles d'apprentissage profond (deep learning).")
bullet("Utilisation de donnees reelles de plusieurs usines.")
bullet("Deploiement embarque (edge AI) dans l'usine.")

out = ROOT / "reports" / "final_report.docx"
doc.save(out)
print(f"Rapport genere : {out}")
print(f"Paragraphes : {len(doc.paragraphs)}")
