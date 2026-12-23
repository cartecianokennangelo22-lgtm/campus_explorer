import json

def normalize_users(raw_records):
    ids = []
    names = []
    emails = []
    cities = []
    companies = []

    for record in raw_records:
        city = record.get("address", {}).get("city", "Unknown")
        company = record.get("company", "Unknown")
        ids.append(record["id"])
        names.append(record["name"])
        emails.append(record["email"])
        cities.append(city)
        companies.append(company)

with open("sample.json", "r", encoding="utf-8") as data:
    sample = json.load(data)
    normalize_users(sample)