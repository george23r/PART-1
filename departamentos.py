import requests

url = "https://api-colombia.com/api/v1/Department"

respuesta = requests.get(url)

departamentos = respuesta.json()

for departamento in departamentos:

    print("Nombre:", departamento["name"])
    print("Descripción:", departamento["description"])

    if departamento["cityCapital"] is not None:

        print("Capital:", departamento["cityCapital"]["name"])

        print(
            "Descripción capital:",
            departamento["cityCapital"]["description"]
        )

    print("-" * 40)