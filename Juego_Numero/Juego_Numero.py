import random

# El número aleatorio que el usuario debe adivinar con la suma de sus dos números.
numero_aleatorio = random.randint(2, 30)

# Variables de control del juego
juego_ganado = False
intentos = 0
MAX_INTENTOS = 30

# Mensaje inicial del juego
print("¡Adivina el número secreto! 🎲")
print("Debes ingresar dos números cuya suma sea igual al número secreto.")
print("Tienes 30 intentos para lograrlo.")
print("-" * 50)

# Bucle principal del juego
while not juego_ganado and intentos < MAX_INTENTOS:
    print(f"Intento {intentos + 1}/{MAX_INTENTOS}")
    try:
        numero1 = int(input("Introduce el primer número: "))
        numero2 = int(input("Introduce el segundo número: "))
        
        suma = numero1 + numero2
    
        if suma == numero_aleatorio:
            juego_ganado = True
            print("\n¡Felicitaciones! ¡Has ganado! 🎉")
            print(f"La suma ({suma}) es igual al número secreto ({numero_aleatorio}).")
        else:
            print("La suma no coincide. Sigue intentando. 🔄")
            intentos += 1
    except ValueError:
        print("Error: Ingresa solo números enteros. Vuelve a intentarlo.")

# Mensaje final si se acaban los intentos
if not juego_ganado:
    print("\nHas perdido. Se acabaron los intentos. 😔")
    print(f"El número secreto era {numero_aleatorio}.")