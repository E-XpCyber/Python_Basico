# Contraseña correcta para la validación
CONTRASENA_CORRECTA = "123456"
MAX_INTENTOS = 3

# Bucle para permitir 3 intentos de contraseña
for i in range(MAX_INTENTOS):
    c_usuario = input(f"Ingrese su contraseña (Intento {i + 1}/{MAX_INTENTOS}): ")

    if c_usuario == CONTRASENA_CORRECTA:
        print("\nAcceso permitido. ✅")
        break  # El bucle termina si la contraseña es correcta
else:
    # Este bloque 'else' se ejecuta solo si el bucle termina sin un 'break'
    print("\nHas superado el número de intentos. 🚫")
    print("TU CUENTA HA SIDO BLOQUEADA. 🔒")