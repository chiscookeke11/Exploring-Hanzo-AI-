import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()

BASE = "https://api.hanzo.ai"
api_key = os.environ.get("HANZO_API_KEY")

if not api_key:
    raise SystemExit("HANZO_API_KEY is not set. Check your .env file.")

print(f"Using key ending ...{api_key[-4:]}")
headers = {
    "Authorization": f"Bearer {api_key}"
}


def show(label, path):
    """Call one GET endpoint and print the result neatly"""
    response = requests.get(BASE + path, headers=headers, timeout=30)
    print(f"\n--- {label} (HTTP {response.status_code}) --- ")
    try:
        print(json.dumps(response.json(), indent=2))
    except ValueError:
        print(response.text[:500])


show("Balance", "/v1/billing/balance")
show("Limits", "/v1/ai/limits")