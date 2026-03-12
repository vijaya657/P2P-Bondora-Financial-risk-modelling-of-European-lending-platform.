from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI()

pipeline = joblib.load("credit_default_pipeline.pkl")

class LoanData(BaseModel):

    BidsPortfolioManager: float
    NewCreditCustomer: int
    VerificationType: int
    Amount: float
    LoanDuration: int
    MonthlyPayment: float
    IncomeTotal: float
    LiabilitiesTotal: float
    MonthlyPaymentDay: int
    CreditScoreEsMicroL: float
    NoOfPreviousLoansBeforeLoan: int
    AmountOfPreviousLoansBeforeLoan: float
    PreviousRepaymentsBeforeLoan: float
    Country_ES: int
    Country_FI: int


@app.post("/predict")
def predict(data: LoanData):

    df = pd.DataFrame([data.dict()])

    prediction = pipeline.predict(df)[0]
    probability = pipeline.predict_proba(df)[0][1]

    return {
        "Default Prediction": int(prediction),
        "Default Probability": float(probability)
    }