# Importando la librería de matemáticas
import math

# Solicitar los coeficientes de la ecuación cuadrática (ax^2 + bx + c = 0)
print("Ecuación cuadrática: ax^2 + bx + c = 0")
a = int(input("Ingrese el valor de a: "))
b = int(input("Ingrese el valor de b: "))
c = int(input("Ingrese el valor de c: "))

# Calcular el discriminante
discriminante = b**2 - 4*a*c

# Verificar si hay raíces reales
if discriminante > 0:
    # Dos raíces reales y distintas
    x1 = (-b + math.sqrt(discriminante)) / (2*a)
    x2 = (-b - math.sqrt(discriminante)) / (2*a)
    print("\nLa ecuación tiene dos raíces reales:")
    print(f"Raíz x1 = {x1}")
    print(f"Raíz x2 = {x2}")
elif discriminante == 0:
    # Una sola raíz real
    x1 = -b / (2*a)
    print("\nLa ecuación tiene una única raíz real:")
    print(f"Raíz x = {x1}")
else:
    # No hay raíces reales, solo complejas
    print("\nLa ecuación no tiene raíces reales. 🚫")
    print("El valor del discriminante es negativo.")