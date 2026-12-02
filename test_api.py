from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


# Sample customer data for testing
customer_data = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 12,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "DSL",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 29.85,
    "TotalCharges": 358.2
}


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict_endpoint():
    response = client.post("/predict", json=customer_data)

    assert response.status_code == 200

    result = response.json()

    assert "churn_prediction" in result
    assert "churn_probability" in result

    assert result["churn_prediction"] in ["Yes", "No"]
    assert 0 <= result["churn_probability"] <= 1


def test_missing_field_returns_422():
    invalid_data = customer_data.copy()
    del invalid_data["gender"]

    response = client.post("/predict", json=invalid_data)

    assert response.status_code == 422


def test_invalid_senior_citizen_value_returns_422():
    invalid_data = customer_data.copy()
    invalid_data["SeniorCitizen"] = 2

    response = client.post("/predict", json=invalid_data)

    assert response.status_code == 422
