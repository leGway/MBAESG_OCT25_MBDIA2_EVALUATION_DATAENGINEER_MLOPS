# Projet MLOps : Prédiction des Prix de l'Immobilier

![Interface de l'Application](assets/05_final_app.png)

**Contexte Technique :** Déploiement d'un pipeline de Machine Learning *End-to-End* en exploitant la puissance de l'écosystème Snowflake (Snowpark, Notebooks intégrés, Model Registry).

---

## Équipe Projet
* **Godwin Ayita** 
* **Johann Thébault** 
* **Clément CORNUAULT**

## Étapes 1 & 2 : Ingestion, Débogage et Restructuration des Données (Flattening)

La première phase du projet consiste à établir une connexion robuste entre Snowflake et notre Data Lake hébergé sur AWS S3. 
L'analyse initiale des données brutes a révélé une structure complexe : au lieu d'un format tabulaire classique (CSV), le dataset se présentait sous la forme d'un unique tableau JSON englobant la totalité des enregistrements.

Afin de transformer cette donnée semi-structurée en une base fiable et optimisée pour nos algorithmes, nous avons mis en place le traitement suivant :

1. **Définition d'un contrat de lecture strict (`FILE FORMAT`) :** Configuration du moteur Snowflake pour forcer l'éclatement du tableau JSON principal dès l'ingestion (`STRIP_OUTER_ARRAY = TRUE`).
2. **Aplatissement et Typage (Flattening) :** Extraction dynamique et conversion de chaque nœud JSON pour reconstruire un schéma relationnel propre, composé de nos colonnes cibles (prix, surface, nombre de chambres, etc.).
3. **Persistance des données :** Sauvegarde de ce jeu de données structuré et nettoyé au sein d'une table Snowflake permanente.

![Aperçu des données nettoyées](assets/01_data_preview.png)

---

## Étape 3 : Exploration & Importance des Caractéristiques (Feature Engineering)

Maintenant que nos données sont parfaitement structurées dans Snowflake, nous devons comprendre quelles variables ont le plus d'impact sur le prix avant de configurer notre modèle final. 

Plutôt que de nous limiter à une simple matrice de corrélation (qui ne détecte que les relations linéaires), nous avons opté pour une approche Machine Learning plus avancée :

1. **Chargement & Encodage :** Extraction de la table via Snowpark vers Pandas, puis conversion des variables textuelles ("yes"/"no") en variables numériques (1/0).
2. **Analyse Linéaire :** Une première Heatmap pour repérer les tendances évidentes.
3. **Modèle Exploratoire (Feature Importance) :** Entraînement d'un premier algorithme *Random Forest* "brouillon" pour classer mathématiquement les caractéristiques selon leur pouvoir prédictif réel. La surface habitable (`AREA`) s'avère être le critère le plus déterminant.

![Matrice de Corrélation](assets/02_heatmap.png)
![Importance des caractéristiques](assets/02a_caracteristiques.png)

---

## Étape 4 : Machine Learning & Métriques
Le modèle final a été entraîné directement sur les ressources de calcul de Snowflake (Warehouse), sans extraction des données vers l'extérieur.

* **Algorithme** : Forêt Aléatoire (Random Forest).
* **Performance** : Nous avons atteint un score de détermination $R^2 = 0.86$, ce qui signifie que le modèle explique 86% de la variance des prix.

![Métriques d'entraînement](assets/03_training_metrics.png)

---

## Étape 5 : MLOps & Model Registry
Le modèle validé est enregistré dans le registre Snowflake sous la version **V1.0**. Cela garantit la traçabilité, la gouvernance, et permet de passer facilement d'un environnement de développement à la production.

![Registre des modèles](assets/04_model_registry.png)

---

## Étape 6 : Application Métier (Streamlit)
L'application finale permet aux utilisateurs non techniques (ex: agents immobiliers) d'interagir avec l'IA. Elle est conçue pour être sobre, rapide et sécurisée.

* **Devise** : Les prix sont exprimés en **Dollars ($)**, conformément au dataset d'origine.
* **Interface** : Design sombre "Enterprise". Le backend reçoit les saisies de l'utilisateur, interroge le modèle en production via le Registry, et renvoie l'estimation instantanément.

![Détail d'une simulation de prix](assets/06_simulation_result.png)

---

##  Structure du Dépôt GitHub
```text
├── assets/             # Captures d'écran et graphiques de l'application
├── notebooks/          # Notebooks de préparation et d'entraînement (Snowpark Python)
├── sql/                # Scripts de provisionnement de l'infrastructure Snowflake
└── app/                # Code source de l'application front-end Streamlit