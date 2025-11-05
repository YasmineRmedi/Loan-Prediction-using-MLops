import pandas as pd
import joblib
from src.preprocess import preprocess_single_input


def predict_single(input_dict):
    # Vérifie que c'est bien un dictionnaire
    if not isinstance(input_dict, dict):
        raise ValueError("input_dict doit être un dictionnaire")
    
    # Préprocess directement le dictionnaire
    df_processed = preprocess_single_input(input_dict)
    
    # Charge le modèle
    model = joblib.load("models/loan_approval_model.pkl")
    
    # Prédiction
    prediction = model.predict(df_processed)
    return int(prediction[0])
