import requests
import sys

# Replace this URL with your deployed Render URL or test locally at http://127.0.0.1:8000
BASE_URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"

print(f"Testing endpoint at: {BASE_URL}\n")

# 1. Health check
try:
    health_resp = requests.get(f"{BASE_URL}/")
    print("1. Health Check GET /")
    print("   Status Code:", health_resp.status_code)
    print("   Response:", health_resp.json())
except Exception as e:
    print("   Failed to connect to /:", e)

print("-" * 50)

# 2. Prediction test
payload = {
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}

try:
    predict_resp = requests.post(f"{BASE_URL}/predict", json=payload)
    print("2. Prediction POST /predict")
    print("   Status Code:", predict_resp.status_code)
    print("   Response:", predict_resp.json())
except Exception as e:
    print("   Failed to connect to /predict:", e)
