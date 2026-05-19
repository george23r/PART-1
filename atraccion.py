# archivo: atracciones.py

import requests

url = "https://api-colombia.com/api/v1/TouristicAttraction"

respuesta = requests.get(url)
atracciones = respuesta.json()

for atraccion in atracciones:

    print("Atracción:", atraccion["name"])
    print("Descripción:", atraccion["description"])

    if atraccion["city"]:
        print("Ciudad:", atraccion["city"]["name"])

    print("-" * 40)