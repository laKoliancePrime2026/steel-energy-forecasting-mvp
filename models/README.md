# Modèles entraînés

Ce dossier contient les modèles de machine learning entraînés (fichiers `.pkl`).

## Pourquoi les fichiers .pkl ne sont-ils pas sur GitHub ?

Les fichiers de modèles sont volumineux (le Random Forest fait ~190 Mo, au-delà
de la limite de 100 Mo de GitHub). Comme ils se **régénèrent automatiquement**
à partir du code, on ne les stocke pas dans le dépôt — c'est la pratique standard.

## Comment (re)générer les modèles

Depuis la racine du projet :

```bash
.venv/bin/python src/evaluate_models.py
```

Cette commande entraîne les 4 modèles, les enregistre ici (`models/*.pkl`)
et recrée le tableau de comparaison `reports/model_comparison.csv`.
Il faut l'exécuter une fois avant de lancer le dashboard.
