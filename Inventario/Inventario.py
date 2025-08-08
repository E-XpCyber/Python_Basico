# Valores iniciales para cada fruta
manzanas = 20
peras = 15
naranjas = 25

print("Inventario inicial de frutas 🍎🍐🍊")
print("-" * 30)
print(f"Manzanas: {manzanas}")
print(f"Peras: {peras}")
print(f"Naranjas: {naranjas}")
print("-" * 30)

# 1. Calcular el total de frutas
total_frutas = manzanas + peras + naranjas
print(f"Total de frutas en el inventario: {total_frutas}")

# 2. Determinar cuál fruta tiene más unidades
if manzanas > peras and manzanas > naranjas:
    fruta_mas_unidades = "Manzanas"
elif peras > naranjas:
    fruta_mas_unidades = "Peras"
else:
    fruta_mas_unidades = "Naranjas"
print(f"La fruta con más unidades es: {fruta_mas_unidades}")

# 3. Vender 5 unidades de cada fruta (actualizar las variables)
manzanas -= 5
peras -= 5
naranjas -= 5

print("\n--- Después de vender 5 unidades de cada fruta ---")
print(f"Manzanas restantes: {manzanas}")
print(f"Peras restantes: {peras}")
print(f"Naranjas restantes: {naranjas}")