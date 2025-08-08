# Lista de temperaturas registradas en los últimos 4 días
temperaturas = [18, 22, 20, 19]

print("--- Análisis de Temperaturas de los Últimos 4 Días ---")
print(f"Registro de temperaturas: {temperaturas}")
print("-" * 50)

# 1. Calcular el promedio de temperaturas
promedio_temperaturas = sum(temperaturas) / len(temperaturas)

# 2. Encontrar la temperatura más alta y la más baja
temperatura_maxima = max(temperaturas)
temperatura_minima = min(temperaturas)

# Imprimir los resultados
print(f"Temperatura promedio: {promedio_temperaturas:.2f}°C")
print(f"Temperatura máxima: {temperatura_maxima}°C")
print(f"Temperatura mínima: {temperatura_minima}°C")
print("-" * 50)

# 3. Mostrar mensaje según el promedio
if promedio_temperaturas >= 20:
    print("Clasificación del clima: Clima cálido ☀️")
else:
    print("Clasificación del clima: Clima fresco 🌬️")