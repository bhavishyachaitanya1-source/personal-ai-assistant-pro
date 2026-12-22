import requests

api_url = "https://catfact.ninja/fact"

response = requests.get(api_url)
data = response.json()

print("🐱 Random Cat Fact:")
print(data["fact"])