def es_divisible(numero):
    """Verifica si un número es divisible por 7, por 5, o por ambos."""
    divisible_por_7 = numero % 7 == 0
    divisible_por_5 = numero % 5 == 0

    if divisible_por_7 and divisible_por_5:
        return "es divisible por 7 y por 5"
    elif divisible_por_7:
        return "es divisible por 7"
    elif divisible_por_5:
        return "es divisible por 5"
    else:
        return "no es divisible por 7 ni por 5"

def main():
    print("-" * 50)
    print("📒🧮 Verificador de Divisibilidad 🤖📚".center(50))
    print("-" * 50)
    
    try:
        numero = int(input("\n💠 Ingrese un número: "))
        
        resultado = es_divisible(numero)
        
        print(f"\n💠 El número ({numero}) {resultado}. ✅")
        print("-" * 50)
    except ValueError:
        print("\nError: Por favor, ingrese un número entero válido.")

if __name__ == "__main__":
    main()