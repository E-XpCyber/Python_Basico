# Inicializar contadores y sumadores
conteo_positivos = 0
conteo_negativos = 0
suma_positivos = 0
suma_negativos = 0

print("--- Calculadora de Promedios Positivos y Negativos ---")
print("Por favor, ingresa 20 números.")

for i in range(20):
    try:
        numero = int(input(f"Ingrese el número {i + 1}: "))

        if numero >= 0:
            conteo_positivos += 1
            suma_positivos += numero
        else:
            conteo_negativos += 1
            suma_negativos += numero
    except ValueError:
        print("Entrada no válida. Por favor, ingresa un número entero.")

print("-" * 50)

# Calcular y mostrar el promedio de los números positivos
if conteo_positivos > 0:
    promedio_positivos = suma_positivos / conteo_positivos
    print(f"El promedio de los números positivos es: {promedio_positivos:.2f}")
else:
    print("No se ingresaron números positivos, no se puede calcular el promedio. ⚠️")

# Calcular y mostrar el promedio de los números negativos
if conteo_negativos > 0:
    promedio_negativos = suma_negativos / conteo_negativos
    print(f"El promedio de los números negativos es: {promedio_negativos:.2f}")
else:
    print("No se ingresaron números negativos, no se puede calcular el promedio. ⚠️")

print("-" * 50)