# Solicitar el número y el tope de la tabla al usuario
numero = int(input("Ingrese el número para la tabla de multiplicar: "))
tope = int(input("¿Hasta dónde quieres generar la tabla?: "))

# Encabezado de la tabla
print(f"\n--- Tabla de multiplicar del {numero} hasta el {tope} ---")

# Bucle para generar y mostrar la tabla
for i in range(1, tope + 1):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")