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

    filter_users(names, "", cities)

def filter_users(users, search_text, city):
    if search_text == "" or not search_text:
        print(f"No filter. {len(users)} users found.")
        for user in users:
            print(user)
    else:
        filtered_list = []
        for i in range(len(users)):
            user = users[i]
            city_name = city[i]
            if search_text.lower() == user.lower() or search_text.lower() == city_name.lower():
                filtered_list.append(user)

        print(f"{len(filtered_list)} users found.")
        for i in range(len(filtered_list)):
            user = filtered_list[i]
            print(f"{i+1}. {user}")
        if not filtered_list:
            print("No users found.")

with open("sample.json", "r", encoding="utf-8") as data:
    sample = json.load(data)
    normalize_users(sample)