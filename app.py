
import joblib
import pandas as pd
import logging

from fastapi import FastAPI, HTTPException
from schemas import CustomerData

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load the trained model
model = joblib.load("artifacts/churn_model.joblib")

# Create FastAPI application
app = FastAPI(title="Customer Churn Prediction API")


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Customer Churn API is running"
    }


@app.post("/predict")
def predict_churn(customer: CustomerData):

    try:
        # Convert customer details into DataFrame
        input_data = pd.DataFrame([customer.model_dump()])

        # Generate prediction
        prediction = model.predict(input_data)[0]

        # Calculate churn probability
        probability = model.predict_proba(input_data)[0][1]

        return {
            "churn_prediction": "Yes" if prediction == 1 else "No",
            "churn_probability": round(float(probability), 4)
        }

    except Exception:
        logger.exception("Prediction failed")

        raise HTTPException(
            status_code=503,
            detail="Prediction service temporarily unavailable"
        )
