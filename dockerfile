# Utilise une image Python légère
FROM python:3.10-slim

# Définit le dossier de travail
WORKDIR /app

# Copie les dépendances et les installe
COPY requirement.txt .
RUN pip install --no-cache-dir -r requirement.txt

# Copie tout le reste du projet
COPY . .

# Expose le port utilisé par l’API
EXPOSE 8000

# Commande pour démarrer le serveur FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
