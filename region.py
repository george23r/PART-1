import requests

url = "https://api-colombia.com/api/v1/Region"

resquests = requests.get(url)
regions = resquests.json()

for region in regions:
    print("Nombre:", region["name"])
    print("Descripción:", region["description"])

    print("-"*40)