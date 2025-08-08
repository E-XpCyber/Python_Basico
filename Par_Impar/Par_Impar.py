# Solicitar un número al usuario
numero = int(input("Ingrese un número: "))

# Verificar si el número es par o impar usando el operador de módulo
if numero % 2 == 0:
    print("El número es par. ✅")
else:
    print("El número es impar. ❌")

# Imprimir el número ingresado
print(f"El número ingresado es: {numero}")