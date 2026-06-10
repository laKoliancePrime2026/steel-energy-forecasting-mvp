# Données — Steel Industry Energy Consumption

## Source
Jeu de données public **Steel Industry Energy Consumption** du dépôt UCI Machine Learning Repository.
- Fichier brut : `data/raw/Steel_industry_data.csv`
- Fichier préparé : `data/processed/processed_steel_energy.csv` (généré par le notebook 03)

## Dimensions
- **35 040 lignes** : un an de mesures, un relevé toutes les 15 minutes.
- **11 colonnes** au départ.

## Dictionnaire des données

| Colonne | Signification | Rôle |
|---------|---------------|------|
| `date` | Date et heure du relevé (toutes les 15 min) | horodatage |
| `Usage_kWh` | Consommation électrique | **CIBLE (à prédire)** |
| `Lagging_Current_Reactive.Power_kVarh` | Puissance réactive en retard | entrée numérique |
| `Leading_Current_Reactive_Power_kVarh` | Puissance réactive en avance | entrée numérique |
| `CO2(tCO2)` | Émissions de CO2 | entrée numérique |
| `Lagging_Current_Power_Factor` | Facteur de puissance en retard | entrée numérique |
| `Leading_Current_Power_Factor` | Facteur de puissance en avance | entrée numérique |
| `NSM` | Secondes écoulées depuis minuit (0 à 86400) | entrée numérique |
| `WeekStatus` | Semaine (Weekday) ou week-end (Weekend) | entrée catégorielle |
| `Day_of_week` | Jour de la semaine | entrée catégorielle |
| `Load_Type` | Niveau de charge : Light / Medium / Maximum | entrée catégorielle |

## Features créées (pré-traitement)
À partir de la colonne `date`, on ajoute :
- `hour` : heure de la journée (0–23)
- `month` : mois (1–12)
- `is_weekend` : 1 si week-end, sinon 0
- `shift` : équipe de travail (night / morning / afternoon / evening)

## Qualité des données
- **Aucune valeur manquante.**
- Données propres, prêtes à l'emploi après encodage et mise à l'échelle.
