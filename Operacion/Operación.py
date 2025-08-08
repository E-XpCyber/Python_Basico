# Declarar variables
numero1 = 0
numero2 = 0
numero3 = 0

print("--- Calculadora de Operaciones Matemáticas ---")
print("-" * 45)

try:
    # Solicitar los números al usuario
    numero1 = int(input("Ingrese el número 1: "))
    numero2 = int(input("Ingrese el número 2: "))
    numero3 = int(input("Ingrese el número 3: "))

    print("-" * 45)

    # Calcular la potencia (operador correcto es **)
    potencia = numero1 ** numero3
    print(f"Potencia: {numero1} elevado a {numero3} = {potencia}")
    
    # Calcular la división y el residuo, con manejo de error si el divisor es 0
    if numero1 != 0:
        division = numero2 / numero1
        residuo = numero3 % numero2
        print(f"División: {numero2} / {numero1} = {division}")
        print(f"Residuo: {numero3} % {numero2} = {residuo}")
    else:
        print("Error: No se puede dividir por el número 1, ya que es cero. 🚫")
        
except ValueError:
    print("Error: Por favor, ingrese números enteros válidos. 🚫")