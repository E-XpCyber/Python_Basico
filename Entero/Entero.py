def es_par(numero):
    """Verifica si un número es par.
    
    El número cero se considera par.
    """
    return numero % 2 == 0

def main():
    print("--- Verificador de Números Pares o Impares ---")
    
    try:
        numero = int(input("Introduce un número entero: "))
        
        if es_par(numero):
            print(f"El número {numero} es par. ✅")
        else:
            print(f"El número {numero} es impar. ❌")
            
    except ValueError:
        print("Error: Por favor, ingresa un número entero válido.")

if __name__ == "__main__":
    main()