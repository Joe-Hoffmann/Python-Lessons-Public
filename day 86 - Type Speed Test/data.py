import requests

response = requests.get(url="https://dummyjson.com/quotes/random/10")
response.raise_for_status()
data = response.json()