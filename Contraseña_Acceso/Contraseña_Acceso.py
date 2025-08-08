# Contraseña predefinida y constante
CONTRASENA_CORRECTA = "12345"

# Solicitar la contraseña al usuario
contrasena_ingresada = input("Ingrese la contraseña: ")

# Verificar si la contraseña es correcta
if contrasena_ingresada == CONTRASENA_CORRECTA:
    print("¡Bienvenido! ✅")
else:
    print("La contraseña es incorrecta. 🚫")