# Solicitar un número al usuario
numero_ingresado = int(input("Ingrese un número: "))

# Bucle para imprimir una secuencia de números
print("\nSecuencia de números:")
contador = numero_ingresado

# El bucle se ejecuta mientras el contador sea mayor o igual a 0
while contador >= 0:
    print(contador)
    contador -= 3  # Resta 3 en cada iteración