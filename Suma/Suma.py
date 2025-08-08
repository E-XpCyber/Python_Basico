# Inicializar la variable acumuladora
suma = 0

print("--- Sumador de Números ---")

try:
    # Solicitar la cantidad de números a sumar
    cantidad_numeros = int(input("Ingrese la cantidad de números a sumar: "))

    # Bucle para solicitar y sumar cada número
    for i in range(cantidad_numeros):
        # Corregir la sintaxis del input con un f-string
        numero = int(input(f"Ingrese el número {i + 1}: "))
        suma += numero

    # Imprimir el resultado final
    print("\nEl total de la suma es:", suma)

except ValueError:
    print("\nError: Por favor, ingrese un número entero válido. 🚫")