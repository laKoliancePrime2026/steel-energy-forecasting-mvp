"""
app.py - Tableau de bord Streamlit
----------------------------------
Petite application web qui presente le projet :
  - apercu du jeu de donnees
  - graphiques de consommation
  - tableau de comparaison des modeles
  - importance des variables
  - prediction en direct (on choisit des valeurs, le modele predit)

Pour lancer :
    cd steel-energy-forecasting-mvp
    .venv/bin/streamlit run dashboard/app.py
"""
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# On rend le dossier src/ importable.
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from utils import (  # noqa: E402
    load_raw, DATA_RAW, MODELS_DIR, REPORTS_DIR, FIGURES_DIR,
    NUMERIC_FEATURES, CATEGORICAL_FEATURES, TARGET,
)
from data_preprocessing import add_time_features  # noqa: E402

st.set_page_config(page_title="Steel Energy Forecasting", layout="wide")


# --- Chargements (mis en cache pour aller vite) -----------------------
@st.cache_data
def get_data():
    return add_time_features(load_raw())


@st.cache_resource
def get_models():
    models = {}
    for p in sorted(MODELS_DIR.glob("*.pkl")):
        models[p.stem] = joblib.load(p)
    return models


@st.cache_data
def get_comparison():
    path = REPORTS_DIR / "model_comparison.csv"
    if path.exists():
        return pd.read_csv(path, index_col=0)
    return None


df = get_data()
models = get_models()
comparison = get_comparison()

# --- En-tete ----------------------------------------------------------
st.title("Prevision de la consommation energetique - Industrie de l'acier")
st.markdown(
    "Projet de machine learning : predire la consommation electrique "
    "(**Usage_kWh**) d'une usine d'acier a partir de mesures de puissance, "
    "de CO2 et du moment de la journee."
)

# --- Barre laterale : navigation --------------------------------------
section = st.sidebar.radio(
    "Navigation",
    ["Apercu des donnees", "Visualisations", "Comparaison des modeles",
     "Importance des variables", "Prediction en direct"],
)

# =====================================================================
# 1. Apercu des donnees
# =====================================================================
if section == "Apercu des donnees":
    st.header("Apercu du jeu de donnees")
    c1, c2, c3 = st.columns(3)
    c1.metric("Nombre de releves", f"{len(df):,}")
    c2.metric("Nombre de colonnes", df.shape[1])
    c3.metric("Consommation moyenne", f"{df[TARGET].mean():.1f} kWh")
    st.subheader("Premieres lignes")
    st.dataframe(df.head(20))
    st.subheader("Statistiques descriptives")
    st.dataframe(df.describe())

# =====================================================================
# 2. Visualisations
# =====================================================================
elif section == "Visualisations":
    st.header("Visualisations de la consommation")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Distribution de Usage_kWh")
        fig, ax = plt.subplots()
        ax.hist(df[TARGET], bins=50, color="#4C72B0")
        ax.set_xlabel("Consommation (kWh)")
        st.pyplot(fig)

    with col2:
        st.subheader("Consommation moyenne par type de charge")
        means = df.groupby("Load_Type")[TARGET].mean().sort_values()
        fig, ax = plt.subplots()
        means.plot(kind="bar", ax=ax, color="#55A868")
        ax.set_ylabel("Usage_kWh moyen")
        st.pyplot(fig)

    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Consommation moyenne par heure")
        hourly = df.groupby("hour")[TARGET].mean()
        fig, ax = plt.subplots()
        hourly.plot(marker="o", ax=ax, color="#C44E52")
        ax.set_xlabel("Heure"); ax.set_ylabel("Usage_kWh moyen")
        st.pyplot(fig)

    with col4:
        st.subheader("Semaine vs week-end")
        means = df.groupby("WeekStatus")[TARGET].mean()
        fig, ax = plt.subplots()
        means.plot(kind="bar", ax=ax, color="#8172B3")
        ax.set_ylabel("Usage_kWh moyen")
        st.pyplot(fig)

# =====================================================================
# 3. Comparaison des modeles
# =====================================================================
elif section == "Comparaison des modeles":
    st.header("Comparaison des modeles")
    if comparison is not None:
        st.dataframe(comparison.style.format("{:.3f}"))
        best = comparison.index[0]
        st.success(
            f"Meilleur modele : **{best}** "
            f"(R2 = {comparison.loc[best, 'R2']:.3f}, "
            f"MAPE = {comparison.loc[best, 'MAPE(%)']:.2f} %)"
        )
        st.subheader("R2 par modele (plus haut = mieux)")
        fig, ax = plt.subplots()
        comparison["R2"].sort_values().plot(kind="barh", ax=ax, color="#4C72B0")
        ax.set_xlim(0.9, 1.0)
        st.pyplot(fig)
    else:
        st.warning("Lancez d'abord src/evaluate_models.py pour generer le tableau.")

# =====================================================================
# 4. Importance des variables
# =====================================================================
elif section == "Importance des variables":
    st.header("Importance des variables (Random Forest)")
    img = FIGURES_DIR / "10_feature_importance.png"
    if img.exists():
        st.image(str(img))
        st.caption(
            "Les variables en haut sont celles que le modele utilise le plus "
            "pour predire la consommation."
        )
    else:
        st.warning("Image non trouvee. Lancez le notebook 05 pour la generer.")

# =====================================================================
# 5. Prediction en direct
# =====================================================================
elif section == "Prediction en direct":
    st.header("Prediction en direct")
    st.markdown(
        "Choisissez des valeurs ci-dessous : le modele predit la consommation."
    )

    model_name = st.selectbox("Modele", list(models.keys()),
                              index=list(models.keys()).index("random_forest")
                              if "random_forest" in models else 0)
    model = models[model_name]

    col1, col2 = st.columns(2)
    with col1:
        co2 = st.slider("CO2 (tCO2)", 0.0, 0.1, 0.01, 0.001, format="%.3f")
        lag_react = st.slider("Puissance reactive (retard) kVarh", 0.0, 100.0, 10.0)
        lead_react = st.slider("Puissance reactive (avance) kVarh", 0.0, 30.0, 1.0)
        lag_pf = st.slider("Facteur de puissance (retard)", 0.0, 100.0, 80.0)
        lead_pf = st.slider("Facteur de puissance (avance)", 0.0, 100.0, 100.0)
    with col2:
        hour = st.slider("Heure de la journee", 0, 23, 10)
        month = st.slider("Mois", 1, 12, 6)
        weekstatus = st.selectbox("Statut", ["Weekday", "Weekend"])
        day = st.selectbox("Jour", ["Monday", "Tuesday", "Wednesday",
                                    "Thursday", "Friday", "Saturday", "Sunday"])
        load = st.selectbox("Type de charge",
                            ["Light_Load", "Medium_Load", "Maximum_Load"])

    nsm = hour * 3600
    is_weekend = 1 if weekstatus == "Weekend" else 0
    shift = ("night" if hour < 6 else "morning" if hour < 12
             else "afternoon" if hour < 18 else "evening")

    row = pd.DataFrame([{
        "Lagging_Current_Reactive.Power_kVarh": lag_react,
        "Leading_Current_Reactive_Power_kVarh": lead_react,
        "CO2(tCO2)": co2,
        "Lagging_Current_Power_Factor": lag_pf,
        "Leading_Current_Power_Factor": lead_pf,
        "NSM": nsm,
        "hour": hour, "month": month, "is_weekend": is_weekend,
        "WeekStatus": weekstatus, "Day_of_week": day,
        "Load_Type": load, "shift": shift,
    }])

    if st.button("Predire la consommation"):
        pred = model.predict(row)[0]
        st.metric("Consommation predite", f"{pred:.2f} kWh")
