# Variables para almacenar los datos
altura_cm = 0.0
peso_kg = 0.0
imc = 0.0

print("✅ Bienvenido al sistema de cálculo de IMC")
print("-" * 35)

# Solicitar la altura en centímetros
altura_cm = float(input("Por favor, escribe tu altura en centímetros: "))

# Solicitar el peso en kilogramos
peso_kg = float(input("Por favor, escribe tu peso en kilogramos: "))

# Convertir la altura de cm a metros para la fórmula
altura_m = altura_cm / 100

# Calcular el IMC usando la fórmula correcta: peso / (altura_m * altura_m)
imc = peso_kg / (altura_m * altura_m)

# Imprimir el resultado y la clasificación
print("-" * 35)
print(f"Tu IMC es de: {imc:.2f}")

if imc < 18.5:
    print("Clasificación: Bajo peso")
elif 18.5 <= imc < 25:
    print("Clasificación: Peso normal")
elif 25 <= imc < 30:
    print("Clasificación: Sobrepeso")
else:
    print("Clasificación: Obesidad")
print("-" * 35)