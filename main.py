import json
import requests

url = "https://api-colombia.com/api/v1/Country/Colombia"

respuesta = requests.get(url)
data = respuesta.json()

print("Nombre:", data["name"])
print("Descripción:", data["description"])
print("Código moneda:", data["currencyCode"])