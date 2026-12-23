import json

def save_json(records, path = "output.json"):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)