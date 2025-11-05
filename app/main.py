from fastapi import FastAPI
from pydantic import BaseModel
from src.predict import predict_single

app = FastAPI(title="Loan Prediction API")

# Format d'entrée
class LoanData(BaseModel):
    loan_id: int = None
    no_of_dependents: int
    education: str
    self_employed: str
    income_annum: float
    loan_amount: float
    loan_term: int
    cibil_score: float
    residential_assets_value: float
    commercial_assets_value: float
    luxury_assets_value: float
    bank_asset_value: float

@app.get("/")
def home():
    return {"message": "Loan Prediction API is running 🚀"}

@app.post("/predict")
def predict(data: LoanData):
    result = predict_single(data.dict())
    return {"prediction": result}
