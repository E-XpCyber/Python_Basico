# Muestra un mensaje de bienvenida
print("--- Calculadora de Promedio de Notas 🧑‍🎓 ---")
print("Descubre si has aprobado el curso.")
print("-" * 40)

# Solicita al usuario que ingrese las 4 notas
nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))
nota4 = float(input("Ingrese la nota 4: "))

# Calcular el promedio de las notas
promedio_final = (nota1 + nota2 + nota3 + nota4) / 4

# Evaluar el promedio para determinar el resultado
print("-" * 40)
if promedio_final >= 3.0:
    print("¡Felicidades! Has aprobado el curso. 🎉")
else:
    print("Lo siento, has reprobado el curso. 😔")

# Muestra el resultado final
print(f"Tu promedio final es: {promedio_final:.2f}")
print("-" * 40)