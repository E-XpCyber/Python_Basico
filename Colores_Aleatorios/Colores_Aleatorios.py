import random

# Lista para almacenar los colores
colores = []

# Bucle para solicitar 4 colores al usuario
for i in range(4):
    color = input(f"Ingrese el color {i + 1}: ")
    colores.append(color)

# Seleccionar un color aleatorio de la lista
color_aleatorio = random.choice(colores)
    
# Imprimir el resultado
print(f"\nUn color aleatorio es: {color_aleatorio}")