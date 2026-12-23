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

def filter_users(users, search_text, city):
    if search_text == "" or not search_text:
        print(f"No filter. {len(users)} users found.")
        for i in range(len(users)):
            name = users[i]
            city_name = city[i]
            print(f"{i+1}. {name} - {city_name}")
    else:
        filtered_users = []
        filtered_cities = []
        for i in range(len(users)):
            user = users[i]
            city_name = city[i]
            if search_text.lower() == user.lower() or search_text.lower() == city_name.lower():
                filtered_users.append(user)
                filtered_cities.append(city_name)

        print(f"{len(filtered_users)} users found.")
        for i in range(len(filtered_users)):
            user = filtered_users[i]
            city_name = filtered_cities[i]
            print(f"{i+1}. {user} - {city_name}")
        if not filtered_users:
            print("No users found.")
