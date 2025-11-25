import requests
import json

try:
    response = requests.post(
        "http://localhost:8000/api/chat",
        json={"query": "What is the price of AAPL?"}
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")
