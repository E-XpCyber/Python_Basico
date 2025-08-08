# Precios de los toppings y el helado base
PRECIOS_TOPPINGS = {
    "oreo": 1.00,
    "kitkat": 1.50,
    "brownie": 0.75,
    "leche condensada": 0.95
}
PRECIO_HELADO_BASE = 1.90

# Solicitamos el topping
opciones = list(PRECIOS_TOPPINGS.keys())
opciones.append("ninguno")
topping_elegido = input(f"¿Qué topping desea? ({', '.join(opciones)}): ").lower()

# Verificamos si el topping es válido o si no desea ninguno
if topping_elegido not in PRECIOS_TOPPINGS and topping_elegido != "ninguno":
    print("❌ No tenemos este topping, lo sentimos.")
    # El programa se detiene aquí si la opción no es válida
else:
    # Calculamos el precio final
    precio_final = PRECIO_HELADO_BASE
    if topping_elegido in PRECIOS_TOPPINGS:
        precio_final += PRECIOS_TOPPINGS[topping_elegido]

    # Imprimimos el precio con dos decimales
    print(f"✅ El precio del helado es de ${precio_final:.2f}")