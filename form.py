import requests

def obtener_datos(url):
    resquests = requests.get(url)
    return resquests.json()

while True:

    print("\n===== MENÚ =====")
    print("1. Información general de Colombia")
    print("2. Departamentos")
    print("3. Regiones")
    print("4. Atracciones turísticas")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        pais = obtener_datos(
            "https://api-colombia.com/api/v1/Country/Colombia"
        )

        print("\nNombre:", pais["name"])
        print("Descripción:", pais["description"])
        print("Código moneda:", pais["currencyCode"])

    elif opcion == "2":

        departamentos = obtener_datos(
            "https://api-colombia.com/api/v1/Department"
        )

        for dep in departamentos:

            print("\nDepartamento:", dep["name"])
            print("Descripción:", dep["description"])

            if dep["cityCapital"]:
                print("Capital:", dep["cityCapital"]["name"])
                print(
                    "Descripción capital:",
                    dep["cityCapital"]["description"]
                )

            print("-" * 40)

    elif opcion == "3":

        regiones = obtener_datos(
            "https://api-colombia.com/api/v1/Region"
        )

        for region in regiones:

            print("\nRegión:", region["name"])
            print("Descripción:", region["description"])

            print("-" * 40)

    elif opcion == "4":

        atracciones = obtener_datos(
            "https://api-colombia.com/api/v1/TouristicAttraction"
        )

        for atraccion in atracciones:

            print("\nAtracción:", atraccion["name"])
            print("Descripción:", atraccion["description"])

            if atraccion["city"]:
                print("Ciudad:", atraccion["city"]["name"])

            print("-" * 40)

    elif opcion == "5":
        print("Programa finalizado")
        break

    else:
        print("Opción inválida")