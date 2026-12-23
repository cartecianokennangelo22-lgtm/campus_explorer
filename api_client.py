import json

import requests

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print(response.json())
    except json.JSONDecodeError as err:
        print(f"Invalid JSON: {err.msg}")
fetch_users()