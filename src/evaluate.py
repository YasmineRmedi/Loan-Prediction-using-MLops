"""Chargement du modèle et évaluation sur un jeu de test simple.
Ce fichier suppose que train.py a déjà généré models/model.pkl et models/metrics.json
"""
import joblib
import os
import json
from sklearn.metrics import classification_report
import pandas as pd
from src.preprocess import load_data, preprocess
from sklearn.model_selection import train_test_split


ROOT = os.path.dirname(os.path.dirname(__file__)) if __name__ == "__main__" else os.path.join(os.path.dirname(__file__), '..')
ARTIFACTS_DIR = os.path.join(ROOT, 'models')
MODEL_PATH = os.path.join(ARTIFACTS_DIR, 'model.pkl')


def load_model():
    return joblib.load(MODEL_PATH)


def evaluate_model(model, X_test, y_test):
    """Évalue le modèle et affiche le rapport de classification."""
    y_pred = model.predict(X_test)
    report = classification_report(y_test, y_pred)
    print("Classification Report:\n", report)


def print_metrics():
    metrics_path = os.path.join(ARTIFACTS_DIR, 'metrics.json')
    if os.path.exists(metrics_path):
        with open(metrics_path) as f:
            print(json.load(f))
    else:
        print('Aucun metrics.json trouvé. Entraîne d\'abord le modèle.')


if __name__ == '__main__':
    # Charger les données, préprocess et diviser en ensembles d'entraînement et de test
    df = load_data()
    target_col = 'Loan_Status' if 'Loan_Status' in df.columns else 'target'
    y = df[target_col]
    X = df.drop(columns=[target_col])
    X_processed = preprocess(X)
    X_train, X_test, y_train, y_test = train_test_split(X_processed, y, test_size=0.2, random_state=42)

    # Charger le modèle
    model = load_model()

    # Évaluer le modèle sur l'ensemble de test
    evaluate_model(model, X_test, y_test)

    # Afficher les métriques
    print_metrics()