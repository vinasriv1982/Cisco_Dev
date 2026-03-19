import requests
import json
url =  "https://swapi.dev/api/"
endpoint = "/people"
response = requests.get(url + endpoint)
data = response.json()
print(data["results"][0]["name"])
