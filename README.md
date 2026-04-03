# House Pricing Predictor : Pipeline MLOps Bout-en-Bout sur Snowflake

![Interface de l'Application](assets/05_final_app.png)

## Participants du Groupe
* **[Prénom Nom 1]** 
* **[Prénom Nom 2]** 
* **[Prénom Nom 3]** 

---

## Présentation du Projet
Ce projet consiste en la création d'un pipeline complet de **Machine Learning** intégré à l'écosystème **Snowflake**. L'objectif est de fournir une estimation précise du prix de vente d'un bien immobilier en fonction de ses caractéristiques (surface, chambres, climatisation, etc.) pour aider les agents immobiliers dans leur prise de décision.

---

## Architecture Technique
Le workflow suit les étapes standard du **MLOps** :
1. **Ingestion** : Chargement des données brutes (JSON) depuis un bucket **AWS S3**.
2. **Transformation** : Nettoyage et "flattening" des données avec **Snowpark**.
3. **Analyse** : Étude de corrélation des features (Heatmap).
4. **Modélisation** : Entraînement d'un algorithme **RandomForestRegressor**.
5. **Registre** : Stockage et versioning du modèle dans le **Snowflake Model Registry**.
6. **Déploiement** : Interface interactive développée avec **Streamlit**.

---

## Étape 1 : Data Engineering (S3 vers Snowflake)
Les données sont ingérées depuis un stockage cloud externe. Nous avons configuré un `STAGE` et un `FILE_FORMAT` spécifique pour traiter les tableaux JSON complexes.

![Aperçu des données nettoyées](assets/01_data_preview.png)

---

## Étape 2 : Exploration & Feature Engineering
Une analyse exploratoire a permis de valider les corrélations entre les variables. Nous avons converti les variables catégorielles en numériques (Encoding) pour que le modèle puisse les interpréter.

![Matrice de Corrélation](assets/02_heatmap.png)

---

## Étape 3 : Machine Learning & Métriques
Le modèle a été entraîné directement sur les ressources de calcul de Snowflake (Warehouse).

* **Algorithme** : Forêt Aléatoire (Random Forest).
* **Performance** : Nous avons atteint un score de détermination $R^2 = 0.86$, ce qui signifie que le modèle explique 86% de la variance des prix.

![Métriques d'entraînement](assets/03_training_metrics.png)

---

## Étape 4 : MLOps & Model Registry
Le modèle validé est enregistré dans le registre Snowflake sous la version **V1.0**. Cela garantit la traçabilité et permet de passer facilement d'un environnement de test à la production.

![Registre des modèles](assets/04_model_registry.png)

---

## Étape 5 : Application Métier (Streamlit)
L'application finale permet aux utilisateurs non techniques d'interagir avec l'IA. Elle est conçue pour être sobre, rapide et sécurisée.

* **Devise** : Les prix sont exprimés en **Dollars ($)**, conformément au dataset d'origine.
* **Interface** : Design sombre "Enterprise" avec validation des données de calcul.

![Détail d'une simulation de prix](assets/06_simulation_result.png)

---

## Structure du Dépôt
```text
├── assets/             # Captures d'écran et graphiques
├── notebooks/          # Notebooks de préparation et d'entraînement (Snowpark)
├── sql/                # Scripts de création de l'infrastructure Snowflake
└── app/                # Code source de l'application Streamlit