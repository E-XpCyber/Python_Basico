# Definir tarifas por distancia
TARIFA_CORTA = 5.00      # <= 100 km
TARIFA_MEDIA = 8.00      # 101 - 500 km
TARIFA_LARGA = 10.00     # 501 - 1000 km
TARIFA_EXTREMA = 12.00   # > 1000 km

# Solicitar la distancia al usuario
print("--- Calculadora de Costo de Envío por Distancia 🚚 ---")
distancia_recorrida = int(input("INGRESE LA DISTANCIA RECORRIDA EN KILÓMETROS: "))

# Calcular el costo basado en la distancia
costo_total = 0.0
if distancia_recorrida <= 100:
    costo_total = TARIFA_CORTA
elif distancia_recorrida <= 500:
    costo_total = TARIFA_MEDIA
elif distancia_recorrida <= 1000:
    costo_total = TARIFA_LARGA
else:
    costo_total = TARIFA_EXTREMA

# Imprimir el resultado
print("-" * 50)
print(f"El costo total del envío es: ${costo_total:.2f}")
print("-" * 50)