# Customer Churn Prediction ML

## Project Overview
This project develops a machine learning system to predict whether a telecom customer is likely to leave the service.

The project includes data preprocessing, model comparison, evaluation, model serialization, and a FastAPI inference service. It also demonstrates API benchmarking and data drift monitoring.

## Dataset
The project uses the IBM Telco Customer Churn dataset.

The dataset contains customer information such as tenure, services, contract type, monthly charges, and churn status.

The target variable is `Churn`, which indicates whether a customer left the service.

Please refer to the dataset source and data-loading instructions in the notebook.

## Models
The following models were evaluated:

- Dummy Classifier — baseline
- Logistic Regression
- Random Forest

Logistic Regression was selected based on validation Average Precision (PR-AUC).

## Model Evaluation
The selected Logistic Regression model achieved the following results on the test dataset:

- PR-AUC / Average Precision: 0.659
- Churn recall: approximately 78%
- Churn F1-score: approximately 0.62

The confusion matrix was:

```text
[[571, 205],
 [ 62, 219]]
```

The model was evaluated on unseen test data. Accuracy was not used as the only evaluation metric because identifying churn customers is an important business objective.

## Project Structure

```text
Customer-Churn-Prediction-ML/
├── artifacts/
│   └── churn_model.joblib
├── app.py
├── schemas.py
├── requirements.txt
├── Dockerfile
├── README.md
└── ML assignment notebook
```

## Installation

Make sure Python 3.11 or a compatible Python environment is installed.

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the API

Start the FastAPI application:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

Open the interactive API documentation in your browser:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Health Check

```text
GET /health
```

This endpoint checks whether the API is running.

### Churn Prediction

```text
POST /predict
```

The endpoint accepts customer information, validates the input, and returns a churn prediction and churn probability.

Use the interactive `/docs` page to view the required input fields and test a prediction.

## API Benchmarking

The API was benchmarked using 100 requests.

The measured latency percentiles were:

- p50: 48.25 ms
- p95: 88.69 ms
- p99: 108.49 ms

These measurements represent the local benchmarking experiment and not performance on a deployed production cluster.

## Data Drift Monitoring

Population Stability Index (PSI) was used to compare selected feature distributions between the training and testing datasets.

The observed PSI values were low:

- Tenure: 0.0118
- MonthlyCharges: 0.0166
- TotalCharges: 0.0172

In a production environment, incoming data should be compared regularly against the training baseline. Significant drift should trigger investigation and, when appropriate, model retraining.

## Docker

Docker containerization is optional for this assignment.

To build the image:

```bash
docker build -t churn-api .
```

To run the container:

```bash
docker run -p 8000:8000 churn-api
```

Then open:

```text
http://127.0.0.1:8000/docs
```

## Reproducibility

The notebook contains the data preparation, model training, evaluation, and monitoring workflow.

The API uses the saved model artifact and the dependencies listed in `requirements.txt`.

## Running Tests
To install the testing packages, run:

```bash
pip install pytest httpx
pytest Test/test_api.py
```




