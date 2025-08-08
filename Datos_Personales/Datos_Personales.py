# Variables para almacenar los datos personales
nombre = ""
fecha_nacimiento = ""
telefono = ""

# Solicitar los datos al usuario
nombre = input("Ingrese su Nombre: ")
fecha_nacimiento = input("Ingrese su Fecha de Nacimiento: ")
telefono = input("Ingrese su Número de Teléfono: ")

# Imprimir los datos personales
print("\n--- Tus Datos Personales ---")
print(f"Nombre: {nombre}")
print(f"Fecha de Nacimiento: {fecha_nacimiento}")
print(f"Teléfono: {telefono}")
print("----------------------------")