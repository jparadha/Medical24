import json
import os

# Archivos JSON
archivo_medicamentos = "medicamentos.json"
archivo_laboratorios = "laboratorios.json"

# Crear archivos si no existen
if not os.path.exists(archivo_medicamentos):
    with open(archivo_medicamentos, "w") as archivo:
        json.dump([], archivo)

if not os.path.exists(archivo_laboratorios):
    with open(archivo_laboratorios, "w") as archivo:
        json.dump([], archivo)

# Función para cargar datos
def cargar_datos(nombre_archivo):
    with open(nombre_archivo, "r") as archivo:
        return json.load(archivo)

# Función para guardar datos
def guardar_datos(nombre_archivo, datos):
    with open(nombre_archivo, "w") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

# Agregar medicamento
def agregar_medicamento():

    medicamentos = cargar_datos(archivo_medicamentos)

    nombre = input("Ingrese nombre del medicamento: ").strip()

    if not nombre:
        print("\nError: Debe ingresar un nombre.\n")
        return

    tipo = input("Ingrese tipo del medicamento: ").strip()

    if not tipo:
        print("\nError: Debe ingresar un tipo.\n")
        return

    cantidad = int(input("Ingrese cantidad disponible: "))

    # Verificar si el medicamento ya existe
    for medicamento in medicamentos:

        if medicamento["nombre"].lower() == nombre.lower():

            # Actualizar stock existente
            medicamento["cantidad"] += cantidad

            guardar_datos(archivo_medicamentos, medicamentos)

            print("\nStock actualizado correctamente.\n")
            return

    # Crear nuevo medicamento
    medicamento = {
        "nombre": nombre,
        "tipo": tipo,
        "cantidad": cantidad
    }

    medicamentos.append(medicamento)

    guardar_datos(archivo_medicamentos, medicamentos)

    print("\nMedicamento agregado correctamente.\n")

# Agregar laboratorio
def agregar_laboratorio():

    laboratorios = cargar_datos(archivo_laboratorios)

    nombre = input("Ingrese nombre del laboratorio: ").strip()

    if not nombre:
        print("\nError: Debe ingresar un nombre.\n")
        return

    ubicacion = input("Ingrese ubicación del laboratorio: ").strip()

    if not ubicacion:
        print("\nError: Debe ingresar una ubicación.\n")
        return

    # Verificar si el laboratorio ya existe
    for laboratorio in laboratorios:

        if laboratorio["nombre"].lower() == nombre.lower():

            print("\nError: El laboratorio ya existe.\n")
            return

    laboratorio = {
        "nombre": nombre,
        "ubicacion": ubicacion
    }

    laboratorios.append(laboratorio)

    guardar_datos(archivo_laboratorios, laboratorios)

    print("\nLaboratorio agregado correctamente.\n")

# Mostrar información
def mostrar_informacion():

    medicamentos = cargar_datos(archivo_medicamentos)
    laboratorios = cargar_datos(archivo_laboratorios)

    print("\nMEDICAMENTOS")

    for medicamento in medicamentos:
        print(json.dumps(medicamento, indent=4, ensure_ascii=False))

    print("\nLABORATORIOS")

    for laboratorio in laboratorios:
        print(json.dumps(laboratorio, indent=4, ensure_ascii=False))

# Menú principal

print("\nBIENVENIDO AL SISTEMA DE REGISTRO DE MEDICAL24")

while True:

    print("\n1. Agregar medicamento")
    print("2. Agregar laboratorio")
    print("3. Mostrar información")
    print("4. Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":
        agregar_medicamento()

    elif opcion == "2":
        agregar_laboratorio()

    elif opcion == "3":
        mostrar_informacion()

    elif opcion == "4":
        print("\nSaliendo del sistema...")
        break

    else:
        print("\nOpción inválida.\n")