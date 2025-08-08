import random

# Variables
palabras_lista = ["perro", "gato", "loro", "oso", "elefante"]
palabra_secreta = random.choice(palabras_lista)
intentos_restantes = 3

print("¡Bienvenido al Juego!")

# Bucle
while intentos_restantes > 0:
    palabra_adivinada = input(f"Adivina la palabra secreta ({intentos_restantes} intentos restantes): ").lower()

    if palabra_adivinada == palabra_secreta:
        print("¡Acertaste! 🎉")
        break
    else:
        print("¡Fallaste! 😢")
        intentos_restantes -= 1

if intentos_restantes == 0:
    print(f"Has perdido. La palabra secreta era: {palabra_secreta}")
else:
    print("¡Felicidades, has ganado! 🏆")