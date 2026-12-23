import json

import requests

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        with open("sample.json", "w", encoding="utf-8") as sample:
            json.dump(response.json(), sample, indent=2)
    except requests.RequestException as err:
        print(f"Request Failed: {err}")
fetch_users()