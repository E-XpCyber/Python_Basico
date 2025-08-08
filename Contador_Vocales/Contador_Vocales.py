# Este programa cuenta el número de vocales en una palabra.

def contar_vocales(palabra):
    # Convertimos la palabra a minúsculas para contar tanto mayúsculas como minúsculas
    palabra_minuscula = palabra.lower()
    
    # Lista de vocales
    vocales = "aeiou"
    
    # Contador de vocales
    contador_vocal = 0
    
    # Iteramos sobre cada letra de la palabra
    for letra in palabra_minuscula:
        if letra in vocales:
            contador_vocal += 1
            
    return contador_vocal

def main():
    print("-" * 50)
    print("🔠🧮 Contador de Vocales 🤖📚".center(50))
    print("-" * 50)

    palabra_ingresada = input("\n💠 Ingrese una palabra: ")
    
    # Llamamos a la función para contar las vocales
    total_vocales = contar_vocales(palabra_ingresada)

    print(f"\nLa palabra '{palabra_ingresada}' tiene {total_vocales} vocales. ✅")
    print("-" * 50)

if __name__ == "__main__":
    main()