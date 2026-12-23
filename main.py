import api_client, services, storage

records = api_client.fetch_users()

search_key = input("Enter a name or city: ")
