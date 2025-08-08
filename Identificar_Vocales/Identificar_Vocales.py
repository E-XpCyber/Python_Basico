def contar_frecuencia_vocales():
    """Solicita una palabra y cuenta la frecuencia de cada vocal."""
    palabra_ingresada = input("Escribe una palabra: ").lower()
    
    # Usamos un diccionario para almacenar la frecuencia de cada vocal
    frecuencia_vocales = {}
    
    # Recorremos la palabra una sola vez para contar las vocales
    for caracter in palabra_ingresada:
        if caracter in "aeiou":
            # Si la vocal ya está en el diccionario, incrementamos el contador
            # si no, la agregamos con un valor inicial de 1
            frecuencia_vocales[caracter] = frecuencia_vocales.get(caracter, 0) + 1
            
    # Imprimimos el resultado para cada vocal encontrada
    if frecuencia_vocales:
        print("\nFrecuencia de las vocales:")
        for vocal, cantidad in sorted(frecuencia_vocales.items()):
            print(f"La vocal '{vocal}' aparece {cantidad} vez{'es' if cantidad > 1 else ''}.")
    else:
        print("\nLa palabra no contiene vocales.")

# Llamamos a la función principal
contar_frecuencia_vocales()