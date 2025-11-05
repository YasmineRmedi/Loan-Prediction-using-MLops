"""
Script d'entraînement du modèle de prédiction de prêt.
Crée un pipeline avec préprocessing et modèle RandomForest.
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.metrics import accuracy_score, classification_report
import joblib
from src.preprocess import preprocess_data

print("🚀 Démarrage de l'entraînement du modèle...")

# Charger et nettoyer les données
df = preprocess_data("data/loan_approval_dataset.csv")



print(f"✅ Données nettoyées : {df.shape[0]} lignes, {df.shape[1]} colonnes")
print(df.head())

# Séparer les features et la target
X = df.drop(columns=["loan_status"])
y = df["loan_status"]

# Identifier les colonnes numériques et catégorielles
numeric_features = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_features = X.select_dtypes(include=["object"]).columns.tolist()

# Préprocessing : encoder + standardiser
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ]
)

# Pipeline complet
pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", RandomForestClassifier(n_estimators=100, random_state=42))
])

# Division train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Entraînement
pipeline.fit(X_train, y_train)
print("✅ Modèle entraîné avec succès !")

# Évaluation
y_pred = pipeline.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"🎯 Précision du modèle : {accuracy * 100:.2f}%")
print(classification_report(y_test, y_pred))

# Sauvegarde du modèle
joblib.dump(pipeline, "models/loan_approval_model.pkl")
print("💾 Modèle sauvegardé dans 'models/loan_approval_model.pkl'")
