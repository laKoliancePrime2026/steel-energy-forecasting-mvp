"""
build_slides.py
---------------
Genere les slides de presentation finale (slides/final_presentation.pptx),
pour une presentation d'environ 10 minutes, suivant le plan du sujet.
"""
from pathlib import Path
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "reports" / "figures"
COMP = pd.read_csv(ROOT / "reports" / "model_comparison.csv", index_col=0)
best = COMP.index[0]

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BLANK = prs.slide_layouts[6]
BLUE = RGBColor(0x1F, 0x3B, 0x73)
GREY = RGBColor(0x44, 0x44, 0x44)


def add_title_slide(title, subtitle):
    s = prs.slides.add_slide(BLANK)
    box = s.shapes.add_textbox(Inches(1), Inches(2.4), Inches(11.3), Inches(1.5))
    tf = box.text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = title
    r.font.size = Pt(40); r.font.bold = True; r.font.color.rgb = BLUE
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    sub = s.shapes.add_textbox(Inches(1), Inches(4.0), Inches(11.3), Inches(1))
    rs = sub.text_frame.paragraphs[0].add_run(); rs.text = subtitle
    rs.font.size = Pt(20); rs.font.color.rgb = GREY
    sub.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    return s


def add_bullets_slide(title, bullets):
    s = prs.slides.add_slide(BLANK)
    t = s.shapes.add_textbox(Inches(0.7), Inches(0.4), Inches(12), Inches(1))
    rt = t.text_frame.paragraphs[0].add_run(); rt.text = title
    rt.font.size = Pt(30); rt.font.bold = True; rt.font.color.rgb = BLUE
    body = s.shapes.add_textbox(Inches(0.9), Inches(1.6), Inches(11.5), Inches(5.2))
    tf = body.text_frame; tf.word_wrap = True
    for i, b in enumerate(bullets):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        run = para.add_run(); run.text = "•  " + b
        run.font.size = Pt(20); run.font.color.rgb = GREY
        para.space_after = Pt(10)
    return s


def add_image_slide(title, image, note=None):
    s = prs.slides.add_slide(BLANK)
    t = s.shapes.add_textbox(Inches(0.7), Inches(0.3), Inches(12), Inches(0.9))
    rt = t.text_frame.paragraphs[0].add_run(); rt.text = title
    rt.font.size = Pt(28); rt.font.bold = True; rt.font.color.rgb = BLUE
    path = FIG / image
    if path.exists():
        s.shapes.add_picture(str(path), Inches(3.0), Inches(1.3), height=Inches(5.2))
    if note:
        n = s.shapes.add_textbox(Inches(0.9), Inches(6.7), Inches(11.5), Inches(0.6))
        rn = n.text_frame.paragraphs[0].add_run(); rn.text = note
        rn.font.size = Pt(14); rn.font.italic = True; rn.font.color.rgb = GREY
    return s


def add_table_slide(title):
    s = prs.slides.add_slide(BLANK)
    t = s.shapes.add_textbox(Inches(0.7), Inches(0.4), Inches(12), Inches(0.9))
    rt = t.text_frame.paragraphs[0].add_run(); rt.text = title
    rt.font.size = Pt(30); rt.font.bold = True; rt.font.color.rgb = BLUE
    rows, cols = len(COMP) + 1, 5
    tbl = s.shapes.add_table(rows, cols, Inches(1.5), Inches(1.8),
                             Inches(10.3), Inches(3.5)).table
    headers = ["Modele", "MAE", "RMSE", "MAPE (%)", "R2"]
    for j, htext in enumerate(headers):
        c = tbl.cell(0, j); c.text = htext
        c.text_frame.paragraphs[0].runs[0].font.size = Pt(16)
        c.text_frame.paragraphs[0].runs[0].font.bold = True
    for i, (name, r) in enumerate(COMP.iterrows(), start=1):
        vals = [name, f"{r['MAE']:.3f}", f"{r['RMSE']:.3f}",
                f"{r['MAPE(%)']:.2f}", f"{r['R2']:.3f}"]
        for j, v in enumerate(vals):
            c = tbl.cell(i, j); c.text = v
            c.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
    return s


# --- Construction des slides ------------------------------------------
add_title_slide(
    "Prevision de la consommation energetique - Industrie de l'acier",
    "Projet de machine learning - Stage d'un mois")

add_bullets_slide("Motivation", [
    "Une usine d'acier consomme beaucoup d'electricite, de facon variable.",
    "Prevoir la consommation aide a optimiser la production et reduire les couts.",
    "Objectif : predire Usage_kWh a partir de mesures simples.",
    "Cadre : usine intelligente (smart manufacturing).",
])

add_bullets_slide("Le jeu de donnees", [
    "Steel Industry Energy Consumption (depot UCI).",
    "35 040 releves : un an, un releve toutes les 15 minutes.",
    "Cible : Usage_kWh (consommation electrique).",
    "Entrees : puissance reactive, CO2, facteurs de puissance, NSM, jour, charge.",
    "Aucune valeur manquante : donnees propres.",
])

add_image_slide("Resultats de l'EDA : par type de charge",
                "02_usage_by_loadtype.png",
                "La consommation augmente du Light_Load vers le Maximum_Load.")
add_image_slide("Resultats de l'EDA : rythme journalier",
                "05_usage_by_hour.png",
                "La consommation monte le jour et baisse la nuit.")

add_bullets_slide("Methodologie", [
    "Creation de features temporelles (heure, mois, week-end, equipe).",
    "Encodage du texte (OneHot) + mise a l'echelle des nombres (StandardScaler).",
    "Separation 80 % entrainement / 20 % test.",
    "Evaluation avec MAE, RMSE, MAPE et R2.",
])

add_bullets_slide("Les modeles testes", [
    "Regression lineaire (modele de base).",
    "Arbre de decision.",
    "Foret aleatoire (Random Forest).",
    "Gradient Boosting.",
    "XGBoost (optionnel).",
])

add_table_slide("Resultats : comparaison des modeles")

add_image_slide("Predictions vs realite",
                "07_actual_vs_predicted.png",
                f"Meilleur modele : {best}. Les points suivent la diagonale.")
add_image_slide("Importance des variables",
                "10_feature_importance.png",
                "Puissance, CO2 et moment de la journee dominent.")

add_bullets_slide("Demonstration : tableau de bord", [
    "Application Streamlit interactive.",
    "Apercu des donnees et visualisations.",
    "Comparaison des modeles et importance des variables.",
    "Prediction en direct selon les valeurs choisies.",
    "Lancement : streamlit run dashboard/app.py",
])

add_bullets_slide("Conclusion", [
    f"Le {best} predit la consommation avec un R2 de {COMP.loc[best,'R2']:.3f}.",
    f"Erreur moyenne (MAPE) d'environ {COMP.loc[best,'MAPE(%)']:.1f} %.",
    "Les variables de puissance et le moment de la journee sont decisifs.",
    "Un pipeline complet et reproductible a ete livre.",
])

add_bullets_slide("Perspectives", [
    "Detection d'anomalies de consommation.",
    "Modeles d'apprentissage profond (deep learning).",
    "Donnees reelles de plusieurs usines.",
    "Deploiement embarque dans l'usine (edge AI).",
])

out = ROOT / "slides" / "final_presentation.pptx"
prs.save(out)
print(f"Slides generees : {out} ({len(prs.slides.__iter__.__self__._sldIdLst)} slides)")
