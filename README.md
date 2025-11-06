# Loan Prediction

## Description
Le projet **Loan Prediction** utilise des techniques de machine learning pour prédire l'approbation des prêts. Il comprend un pipeline d'entraînement de modèle, une API FastAPI pour les prédictions, et un système d'intégration continue (CI) pour automatiser le processus de développement.

## Table des matières
- [Technologies](#technologies)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [API](#api)
- [MLOps](#mlops)

## Technologies
- Python 3.9
- FastAPI
- scikit-learn
- pandas
- joblib
- Docker
- GitHub Actions

## Installation

1. **Clonez le dépôt :**
```bash
   git clone https://github.com/username/loan_prediction.git
   cd loan_prediction
```

2. **Créez un environnement virtuel et activez-le :**
```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows, utilisez `venv\Scripts\activate`
```

3. **Installez les dépendances :**
```bash
   pip install -r requirements.txt
```

## Utilisation

### Entraînement du modèle
```bash
python -m src.train
```

### Démarrer l'API FastAPI

**Avec Docker :**
```bash
docker build -t loan-prediction:latest .
docker run -p 8000:8000 loan-prediction:latest
```

**Sans Docker :**
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## API

L'API expose les endpoints suivants :

### GET `/`
Point de terminaison de bienvenue.

### POST `/predict`
Effectue une prédiction d'approbation de prêt.

**Exemple de requête :**
```json
{
    "no_of_dependents": 2,
    "education": "Graduate",
    "self_employed": "No",
    "income_annum": 9600000,
    "loan_amount": 29900000,
    "loan_term": 12,
    "cibil_score": 778,
    "residential_assets_value": 2400000,
    "commercial_assets_value": 17600000,
    "luxury_assets_value": 22700000,
    "bank_asset_value": 8000000
}
```

**Exemple de réponse :**
```json
{
  "prediction": "1"
}
```

## MLOps

### Objectif d'utilisation de MLOps pour le modèle Loan Prediction

L'implémentation de MLOps dans ce projet vise à :

#### 1. **Automatisation du cycle de vie du modèle**
- **Entraînement automatisé** : Pipeline CI/CD qui réentraîne le modèle automatiquement lors des mises à jour du code ou des données
- **Déploiement continu** : Automatisation du déploiement de nouvelles versions du modèle via Docker et GitHub Actions
- **Tests automatisés** : Validation de la qualité du modèle avant déploiement

#### 2. **Reproductibilité et versioning**
- **Versioning du code** : Suivi des modifications via Git
- **Versioning des modèles** : Sauvegarde et traçabilité des différentes versions du modèle entraîné
- **Gestion des dépendances** : Environnements reproductibles avec `requirement.txt` et Docker

#### 3. **Monitoring et maintenance**
- **Surveillance des performances** : Suivi de la précision du modèle en production
- **Détection de drift** : Identification des dégradations de performance dues aux changements dans les données
- **Logs et traçabilité** : Enregistrement des prédictions et des erreurs pour analyse

#### 4. **Scalabilité et disponibilité**
- **Conteneurisation** : Déploiement standardisé via Docker pour faciliter la mise à l'échelle
- **API RESTful** : Interface standardisée pour l'intégration avec d'autres systèmes
- **Infrastructure as Code** : Configuration reproductible de l'environnement de production

#### 5. **Collaboration et gouvernance**
- **CI/CD avec GitHub Actions** : Processus standardisé pour toute l'équipe
- **Documentation** : Traçabilité des décisions et processus
- **Validation des changements** : Tests automatiques avant intégration

### Pipeline MLOps actuel
1. **Développement** → Modification du code/modèle
2. **CI/CD** → GitHub Actions exécute les tests et l'entraînement
3. **Validation** → Vérification des métriques de performance
4. **Conteneurisation** → Build de l'image Docker
5. **Déploiement** → Mise en production de l'API
6. **Monitoring** → Suivi des prédictions en temps réel

Cette approche MLOps garantit un modèle de prédiction de prêts fiable, maintenable et évolutif en production.

