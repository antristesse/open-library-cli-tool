import requests

API_URL = "https://openlibrary.org/subjects/fantasy.json"

response = requests.get(API_URL)

data = response.json()

print(data.keys())