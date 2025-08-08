import math

# Solicita al usuario el radio
radio = float(input("Ingrese el radio del círculo: "))

# Calcula el área del círculo y el volumen de la esfera
area_circulo = math.pi * radio ** 2
volumen_esfera = (4 / 3) * math.pi * radio ** 3

# Muestra los resultados en la pantalla
print("El área del círculo es:", area_circulo)
print("El volumen de la esfera es:", volumen_esfera)