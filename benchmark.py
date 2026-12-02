import json
import time
import urllib.request
import urllib.error
import statistics


API_URL = "http://127.0.0.1:8000/predict"
NUM_REQUESTS = 100

# Example customer data matching schemas.py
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


def send_request():
    data = json.dumps(customer_data).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        return response.status


def percentile(values, percent):
    values = sorted(values)

    if len(values) == 1:
        return values[0]

    position = (len(values) - 1) * percent / 100
    lower = int(position)
    upper = min(lower + 1, len(values) - 1)

    fraction = position - lower

    return (
        values[lower] * (1 - fraction)
        + values[upper] * fraction
    )


# Warm-up request
print("Sending warm-up request...")

try:
    send_request()
except Exception as error:
    print("Warm-up request failed:", error)
    print("Make sure the API is running on port 8000.")
    raise SystemExit


latencies = []
successful_requests = 0

print(f"Sending {NUM_REQUESTS} benchmark requests...")

start_time = time.perf_counter()

for i in range(NUM_REQUESTS):
    request_start = time.perf_counter()

    try:
        status_code = send_request()

        request_end = time.perf_counter()
        latency_ms = (request_end - request_start) * 1000

        if status_code == 200:
            successful_requests += 1
            latencies.append(latency_ms)

    except urllib.error.HTTPError as error:
        print(f"Request {i + 1} failed with HTTP {error.code}")

    except Exception as error:
        print(f"Request {i + 1} failed:", error)

end_time = time.perf_counter()

total_time = end_time - start_time

if latencies:
    print("\nBenchmark Results")
    print("----------------")
    print("Successful requests:", successful_requests)
    print("p50 latency:", round(percentile(latencies, 50), 2), "ms")
    print("p95 latency:", round(percentile(latencies, 95), 2), "ms")
    print("p99 latency:", round(percentile(latencies, 99), 2), "ms")
    print("Throughput:", round(successful_requests / total_time, 2), "requests/second")
    print("Total time:", round(total_time, 2), "seconds")
else:
    print("No successful requests were recorded.")
