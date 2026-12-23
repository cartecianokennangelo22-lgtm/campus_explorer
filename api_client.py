import json

import requests

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print(response.json())
    except requests.RequestException as err:
        print(f"Request Failed: {err}")
fetch_users()