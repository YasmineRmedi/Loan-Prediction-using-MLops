"""
Nettoyage et préparation des données d'entraînement.
Gère les valeurs manquantes, les types de colonnes et la normalisation.
"""
import pandas as pd
import numpy as np

def preprocess_data(file_path):
    df = pd.read_csv(file_path)
    print("🔍 Colonnes initiales :", list(df.columns))

    # Supprimer la colonne inutile
    if 'loan_id' in df.columns:
        df = df.drop(columns=['loan_id'])

    # Conversion de la variable cible
    if 'loan_status' in df.columns:
        df['loan_status'] = df['loan_status'].map({' Approved': 1, ' Rejected': 0})

    
    print("\nValeurs manquantes restantes :\n", df.isnull().sum())

    return df
def preprocess_single_input(input_dict):
    
    # Assure que c’est bien un dictionnaire
    if isinstance(input_dict, dict):
        df = pd.DataFrame([input_dict])  # liste contenant un dictionnaire
    else:
        raise ValueError("input_dict doit être un dictionnaire")
    # Ici tu peux continuer le preprocessing (encoder, scaler, etc.)
    return df
