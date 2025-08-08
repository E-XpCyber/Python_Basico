# Variables para los números y la suma
numero_1 = 0
numero_2 = 0
suma_total = 0

# Solicitar dos números al usuario
print("--- Verificador de Dígitos en la Suma ---")
numero_1 = int(input("Ingrese el primer número: "))
numero_2 = int(input("Ingrese el segundo número: "))

# Realizar la suma
suma_total = numero_1 + numero_2

# Comprobar la cantidad de dígitos en la suma
print("-" * 35)
if suma_total >= 100:
    print(f"El resultado ({suma_total}) tiene 3 dígitos o más. ✅")
else:
    print(f"El resultado ({suma_total}) tiene menos de 3 dígitos. ❌")
print("-" * 35)