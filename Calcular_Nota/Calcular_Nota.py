# Muestra un mensaje de bienvenida
print("CALCULA TU NOTA")
print("-" * 20)

# Solicita al usuario que ingrese las 5 notas
nota1 = float(input("INGRESE LA NOTA 1: "))
nota2 = float(input("INGRESE LA NOTA 2: "))
nota3 = float(input("INGRESE LA NOTA 3: "))
nota4 = float(input("INGRESE LA NOTA 4: "))
nota5 = float(input("INGRESE LA NOTA 5: "))

# Calcula el promedio de las notas
promedio = (nota1 + nota2 + nota3 + nota4 + nota5) / 5

# Evalúa el promedio para determinar el resultado
print("-" * 20)
if promedio < 3.0:
    print("HAS FRACASADO 😔")
elif promedio < 3.6:
    print("ESTÁS REGULAR 😐")
elif promedio < 4.0:
    print("PUESTO DISTINGUIDO 😊")
else:
    print("EXCELENCIA ACADÉMICA 🏆")

# Muestra el resultado final con un decimal
print(f"SU NOTA FINAL ES: {promedio:.1f}")
print("-" * 20)